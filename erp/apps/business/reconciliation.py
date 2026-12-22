"""Explicit evidence matching. No posting, balance mutation or automatic matching."""
import csv
import io
from datetime import date
from types import SimpleNamespace

from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.db.models import Q
from django.utils import timezone

from apps.business.models import BankStatement, BankStatementLine
from apps.business.services import biz_emit
from apps.transport.scope import scope
from apps.treasury.models import Operation, Payment, Treasury


def banks(company, user):
    qs = scope(Treasury.objects.filter(company=company, kind='BANK', active=True), SimpleNamespace(user=user))
    return qs.filter(Q(managers=user) | Q(managers__isnull=True)).distinct() if not user.is_superuser else qs


def _bank(company, user, bank):
    if not all(user.has_priv(code) for code in ('BUSINESS.banques.read', 'BUSINESS.banques.statement', 'BUSINESS.banques.edit')):
        raise PermissionDenied
    if not banks(company, user).filter(pk=bank.pk).exists():
        raise PermissionDenied


def _statement_rows(text):
    reader = csv.DictReader(io.StringIO(text.lstrip('\ufeff')))
    try:
        if reader.fieldnames != ['date', 'amount', 'reference']:
            raise ValueError('Colonnes CSV attendues : date,amount,reference')
        yield from reader
    except csv.Error:
        raise ValueError('Fichier CSV invalide') from None


def parse_statement(text):
    rows, refs = [], set()
    for number, row in enumerate(_statement_rows(text), 2):
        try:
            day = date.fromisoformat(row['date'])
            amount = int(row['amount'])
            ref = (row['reference'] or '').strip()
            if not amount or abs(amount) > 9223372036854775807 or not ref or len(ref) > 120 or ref in refs or None in row:
                raise ValueError
        except (ValueError, TypeError, KeyError):
            raise ValueError(f'Ligne CSV invalide : {number}') from None
        refs.add(ref)
        rows.append({'date': day, 'amount': amount, 'reference': ref})
        if len(rows) > 5000:
            raise ValueError('Maximum 5000 lignes par relevé')
    if not rows:
        raise ValueError('Le relevé est vide')
    return rows


@transaction.atomic
def import_statement(company, user, bank, statement_date, opening_balance, rows):
    _bank(company, user, bank)
    # Revalidate serialized preview data at the write boundary.
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['date', 'amount', 'reference'])
    for row in rows:
        writer.writerow([row['date'], row['amount'], row['reference']])
    rows = parse_statement(output.getvalue())
    if abs(opening_balance) > 9223372036854775807:
        raise ValueError('Solde invalide')
    if any(row['date'] > statement_date for row in rows):
        raise ValueError('Une ligne dépasse la date du relevé')
    statement = BankStatement.objects.create(company=company, treasury=bank, date=statement_date,
                                             opening_balance=opening_balance, created_by=user)
    BankStatementLine.objects.bulk_create([BankStatementLine(statement=statement, **row) for row in rows])
    biz_emit('banques', 'import', obj=statement, company=company, user=user, label='Import du relevé bancaire')
    return statement


def movements(statement):
    bank = statement.treasury
    out = []
    for op in Operation.objects.filter(company=statement.company, status__in=['VALIDATED', 'INVALIDATED'], date__lte=statement.date).filter(Q(treasury=bank) | Q(counter_treasury=bank)):
        amount = op.amount if op.kind == 'RECEIPT' or op.kind == 'TRANSFER' and op.counter_treasury_id == bank.pk else -op.amount
        out.append({'key': 'operation:' + str(op.pk), 'date': op.date, 'amount': amount, 'reference': op.number, 'object': op})
    for pay in Payment.objects.filter(company=statement.company, treasury=bank, at__date__lte=statement.date):
        out.append({'key': 'payment:' + str(pay.pk), 'date': timezone.localtime(pay.at).date(), 'amount': pay.amount,
                    'reference': pay.reference or str(pay.pk), 'object': pay})
    return out


@transaction.atomic
def match_line(company, user, line, operation=None, payment=None):
    # Lock the bank first: serializes matching across different statements as well.
    statement = BankStatement.objects.get(pk=line.statement_id, company=company)
    _bank(company, user, statement.treasury)
    Treasury.objects.select_for_update().get(pk=statement.treasury_id)
    line = BankStatementLine.objects.select_for_update().get(pk=line.pk, statement=statement)
    if bool(operation) == bool(payment) or line.operation_id or line.payment_id:
        raise ValueError('Choisissez un mouvement libre')
    movement = next((m for m in movements(statement) if m['object'] == (operation or payment)), None)
    if movement is None or movement['amount'] != line.amount:
        raise ValueError('Le mouvement et le montant doivent correspondre')
    used = BankStatementLine.objects.filter(statement__treasury=statement.treasury)
    used = used.filter(operation=operation) if operation else used.filter(payment=payment)
    if used.exists():
        raise ValueError('Ce mouvement est déjà rapproché')
    line.operation, line.payment, line.matched_by, line.matched_at = operation, payment, user, timezone.now()
    line.save()
    biz_emit('banques', 'match', obj=line, company=company, user=user, label='Rapprochement bancaire',
             diff={'operation': str(line.operation_id or ''), 'payment': str(line.payment_id or '')})


@transaction.atomic
def unmatch_line(company, user, line):
    from apps.sync.guard import require_financial_write
    require_financial_write('business.bankstatementline')
    statement = BankStatement.objects.get(pk=line.statement_id, company=company)
    _bank(company, user, statement.treasury)
    Treasury.objects.select_for_update().get(pk=statement.treasury_id)
    BankStatementLine.objects.filter(pk=line.pk).update(operation=None, payment=None, matched_by=None, matched_at=None)
    biz_emit('banques', 'unmatch', obj=line, company=company, user=user, label='Réouverture du rapprochement bancaire')


def summary(statement):
    lines = list(statement.lines.all())
    total = sum(line.amount for line in lines)
    matched = sum(line.amount for line in lines if line.operation_id or line.payment_id)
    return {'opening': statement.opening_balance, 'closing': statement.opening_balance + total,
            'matched': matched, 'unmatched': total - matched, 'unmatched_count': sum(not (l.operation_id or l.payment_id) for l in lines)}
