"""Moteur d'import / export (§12.11).

1. Dépôt du fichier (CSV ; ou , détecté, UTF-8 / Windows-1252 détecté, XLSX 1re feuille)
2. Contrôle des en-têtes (ordre, casse et accents ignorés)
3. Validation ligne à ligne (mêmes règles que les écrans : requis, formats, unicité)
4. Aperçu : 10 premières lignes + liste complète des erreurs
5. Exécution : TOUT OU RIEN (une transaction) ou LIGNES VALIDES (point de reprise par ligne)
6. Rapport CSV des lignes rejetées
"""
import csv
import io
import unicodedata
from datetime import datetime
from xml.etree.ElementTree import ParseError
from zipfile import BadZipFile

from django.apps import apps as django_apps
from django.core.files.base import ContentFile
from django.db import IntegrityError
from apps.tenancy import db as transaction
from django.utils import timezone

from apps.audit.services import emit
from apps.core.errors import BusinessError, msg
from apps.dataio import targets
from apps.dataio.models import ExportJob, ImportJob, ImportRoutine, ImportRoutineField

PREVIEW_ROWS = 10
BACKUP_THRESHOLD = 1000


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode()
    return s.strip().lower()


def read_table(data: bytes, filename=""):
    """Renvoie (en-têtes, lignes) depuis un CSV ou un XLSX."""
    if filename.lower().endswith(".xlsx"):
        from openpyxl import load_workbook
        from openpyxl.utils.exceptions import InvalidFileException
        try:
            wb = load_workbook(io.BytesIO(data), read_only=True, data_only=True)
            try:
                rows = [["" if c is None else (c.strftime("%d/%m/%Y") if hasattr(c, "strftime") else str(c)) for c in r]
                        for r in wb.worksheets[0].iter_rows(values_only=True)]
            finally:
                wb.close()
        except (BadZipFile, InvalidFileException, ParseError, KeyError, IndexError, ValueError, TypeError, OSError):
            raise BusinessError("IMPORT_HEADERS", missing="fichier XLSX illisible") from None
    else:
        text = None
        for enc in ("utf-8-sig", "cp1252"):
            try:
                text = data.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        if text is None:
            raise BusinessError("IMPORT_HEADERS", missing="encodage illisible")
        first = text.splitlines()[0] if text else ""
        delim = ";" if first.count(";") >= first.count(",") else ","
        rows = list(csv.reader(io.StringIO(text), delimiter=delim))
    rows = [r for r in rows if any(str(c).strip() for c in r)]
    if not rows:
        return [], []
    return [str(h).strip() for h in rows[0]], rows[1:]


def mapping_for(routine):
    lines = list(routine.fields.filter(is_ignored=False))
    if not lines:  # par défaut : colonne -> table.colonne
        lines = [ImportRoutineField(source_column=h, target_field=f"{routine.main_table}.{norm(h)}")
                 for h in routine.header_list]
    return lines


def apply_transform(value, transform, line_no, column):
    v = (value or "").strip()
    if not transform or v == "":
        return v
    kind, _, arg = transform.partition(":")
    if kind == "upper":
        return v.upper()
    if kind == "date":
        fmt = arg.replace("DD", "%d").replace("MM", "%m").replace("YYYY", "%Y") or "%d/%m/%Y"
        for f in (fmt, "%Y-%m-%d"):
            try:
                return datetime.strptime(v, f).date().isoformat()
            except ValueError:
                continue
        raise ValueError(msg("IMPORT_ROW_DATE", l=line_no, value=v))
    if kind == "map":
        pairs = dict(p.split("=", 1) for p in arg.split(",") if "=" in p)
        return pairs.get(v, v)
    return v


def _defaults(routine, user, branch):
    out = {}
    for part in (routine.defaults or "").split(","):
        if "=" not in part:
            continue
        key, val = part.split("=", 1)
        field = key.split(".")[-1].strip()
        val = val.strip()
        out[field] = {"now()": timezone.now(), "current_user": getattr(user, "pk", None),
                      "current_branch": getattr(branch, "pk", None)}.get(val, val)
    return out


def validate_rows(routine, headers, rows):
    """Contrôle en-têtes + lignes ; renvoie (enregistrements, erreurs, avertissements)."""
    expected = routine.header_list
    have = {norm(h) for h in headers}
    missing = [h for h in expected if norm(h) not in have]
    if missing:
        raise BusinessError("IMPORT_HEADERS", missing=", ".join(missing))
    extra = [h for h in headers if norm(h) not in {norm(x) for x in expected}]
    warnings = [f"Colonne ignorée : {h}" for h in extra]
    idx = {norm(h): i for i, h in enumerate(headers)}
    target = targets.get(routine.main_table)
    mapping = mapping_for(routine)
    records, errors = [], []
    for n, row in enumerate(rows, start=2):  # ligne 1 = en-têtes
        rec, row_errs = {}, []
        for m in mapping:
            col = idx.get(norm(m.source_column))
            raw = row[col] if col is not None and col < len(row) else ""
            try:
                val = apply_transform(raw, m.transform, n, m.source_column)
            except ValueError as e:
                row_errs.append({"line": n, "field": m.source_column, "message": str(e)})
                continue
            fname = m.target_field.split(".", 1)[-1]
            if target:
                fname = targets.resolve_field(target, fname)
            rec[fname] = val
            # Contrôle générique « date » : colonnes nommées Date… doivent être des dates valides
            if not m.transform and "date" in norm(m.source_column) and val:
                for f in ("%d/%m/%Y", "%Y-%m-%d"):
                    try:
                        rec[fname] = datetime.strptime(val, f).date().isoformat()
                        break
                    except ValueError:
                        continue
                else:
                    row_errs.append({"line": n, "field": m.source_column, "message": msg("IMPORT_ROW_DATE", l=n, value=val)})
        if target:
            req = target.required
        else:  # table d'un module non installé : contrôle minimal des clés usuelles
            req = [m.target_field.split(".", 1)[-1] for m in mapping
                   if norm(m.source_column) in ("nom", "libelle", "code", "matricule")]
        for f in req:
            if not str(rec.get(f, "")).strip():
                label = next((m.source_column for m in mapping if m.target_field.split(".", 1)[-1] in (f,)), f)
                row_errs.append({"line": n, "field": label, "message": msg("IMPORT_ROW_REQUIRED", l=n, col=label)})
        if target:
            for f, table in target.choices_map.items():
                if rec.get(f):
                    rec[f] = table.get(str(rec[f]).upper(), str(rec[f]).upper())
        if target:
            from apps.tenancy.phones import clean_model_phones, is_phone_field
            from django.core.exceptions import ValidationError
            phone_fields = [name for name in rec if is_phone_field(name) and name in target.fields]
            if phone_fields:
                model = django_apps.get_model(target.model_label)
                instance = None
                if target.natural_key and rec.get(target.natural_key):
                    instance = model.objects.filter(company=routine.company, **{
                        target.natural_key: str(rec[target.natural_key]).upper(),
                    }).first()
                instance = instance or model(company=routine.company)
                for name in phone_fields:
                    setattr(instance, name, rec[name])
                if "country_code" in target.fields and rec.get("country_code"):
                    instance.country_code = rec["country_code"]
                try:
                    clean_model_phones(instance, routine.company)
                except ValidationError as error:
                    for name, reasons in error.message_dict.items():
                        column = next((item.source_column for item in mapping if item.target_field.split(".")[-1] == name), name)
                        row_errs.append({"line": n, "field": column, "message": "; ".join(reasons)})
                else:
                    for name in phone_fields:
                        rec[name] = getattr(instance, name)
        records.append((n, row, rec))
        errors.extend(row_errs)
    return records, errors, warnings


def upload(routine, uploaded, user):
    data = uploaded.read()
    job = ImportJob(routine=routine, file_name=getattr(uploaded, "name", "import.csv"), user=user)
    job.file.save(job.file_name, ContentFile(data), save=False)
    job.save()
    headers, rows = [], []
    try:
        headers, rows = read_table(data, job.file_name)
        records, errors, warnings = validate_rows(routine, headers, rows)
        errors = _preview_errors(routine, records, errors, user)
    except BusinessError as e:
        job.status = ImportJob.FAILED
        job.preview = {"headers": headers, "rows": rows[:PREVIEW_ROWS], "errors": [{"line": 1, "field": "", "message": e.message}],
                       "warnings": []}
        job.rows_total = len(rows)
        job.save()
        return job
    bad = {e["line"] for e in errors}
    job.rows_total = len(records)
    job.rows_error = len(bad)
    job.rows_ok = len(records) - len(bad)
    job.preview = {"headers": headers, "rows": rows[:PREVIEW_ROWS], "errors": errors, "warnings": warnings}
    job.status = ImportJob.VALIDATED
    job.save()
    return job


def _save_record(target, routine, rec, defaults, company):
    obj = _build_record(target, routine, rec, defaults, company)
    if target.model_label != "dataio.ImportRoutine":  # routines are saved while being built
        obj.save()
    return obj


def _build_record(target, routine, rec, defaults, company):
    """Build and fully validate the record an import row would save (shared by preview and import)."""
    model = django_apps.get_model(target.model_label)
    data = {k: v for k, v in rec.items() if k in target.fields}
    for k, v in defaults.items():
        if k not in target.fields:
            raise BusinessError("MAPPING_FIELD", field="defaults", champ=k)
        data.setdefault(k, v)
    if target.model_label == "dataio.ImportRoutine":
        r, _ = ImportRoutine.objects.update_or_create(company=company, label=data["label"], defaults=data)
        return r
    if target.natural_key and data.get(target.natural_key):
        data[target.natural_key] = str(data[target.natural_key]).upper()
        obj = model.objects.filter(company=company, **{target.natural_key: data[target.natural_key]}).first()
    else:
        obj = None
    if obj is None:
        obj = model(company=company)
        if target.model_label == "espace.Contact":
            from apps.core import context
            obj.owner = context.get_user()
    for k, v in data.items():
        setattr(obj, k, v)
    if hasattr(obj, "last_name") and obj.last_name:
        obj.last_name = obj.last_name.upper()
    from apps.tenancy.phones import clean_model_phones
    clean_model_phones(obj, company)
    obj.full_clean(exclude=["company", "owner"])
    return obj


def _preview_errors(routine, records, errors, user):
    """Run the import's own record validation on each row during the preview (QA DEF-23). Nothing is saved."""
    target = targets.get(routine.main_table)
    if target is None or target.model_label == "dataio.ImportRoutine":
        return errors
    from django.core.exceptions import ValidationError
    from apps.core import context
    bad = {e["line"] for e in errors}
    defaults = _defaults(routine, user, None)
    out = list(errors)
    with context.acting_as(user, routine.company):
        for n, row, rec in records:
            if n in bad:
                continue
            try:
                _build_record(target, routine, rec, defaults, routine.company)
            except ValidationError as error:
                details = error.message_dict.items() if hasattr(error, "message_dict") else [("", error.messages)]
                for name, reasons in details:
                    column = next((m.source_column for m in mapping_for(routine)
                                   if m.target_field.split(".")[-1] == name), name)
                    out.append({"line": n, "field": column, "message": "; ".join(reasons)})
            except BusinessError as error:
                out.append({"line": n, "field": "", "message": error.message})
    return out


def run(job: ImportJob, mode, user, branch=None):
    if job.status != ImportJob.VALIDATED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    routine = job.routine
    target = targets.get(routine.main_table)
    if target is None:
        raise BusinessError("IMPORT_TARGET", table=routine.main_table)
    job.mode, job.status = mode, ImportJob.RUNNING
    job.save(update_fields=["mode", "status"])
    if job.rows_total > BACKUP_THRESHOLD:
        from apps.plateforme.services.backups import run_backup
        job.pre_backup = run_backup(routine.company, routine.module_code, origin="MANUAL", user=user)
    data = job.file.open("rb").read()
    headers, rows = read_table(data, job.file_name)
    records, errors, _w = validate_rows(routine, headers, rows)
    bad = {}
    for e in errors:
        bad.setdefault(e["line"], []).append(e["message"])
    defaults = _defaults(routine, user, branch)
    ok, rejected = 0, []
    try:
        if mode == ImportJob.ALL_OR_NOTHING:
            if bad:
                raise BusinessError("IMPORT_ROW_REQUIRED", l=min(bad), col="(voir le rapport)")
            with transaction.atomic():
                for n, row, rec in records:
                    _save_record(target, routine, rec, defaults, routine.company)
                    ok += 1
        else:
            for n, row, rec in records:
                if n in bad:
                    rejected.append((n, row, "; ".join(bad[n])))
                    continue
                try:
                    with transaction.atomic():
                        _save_record(target, routine, rec, defaults, routine.company)
                    ok += 1
                except Exception as e:  # validation / unicité
                    detail = "; ".join(sum(e.message_dict.values(), [])) if hasattr(e, "message_dict") else str(e)
                    rejected.append((n, row, detail))
        job.status = ImportJob.DONE
    except BusinessError:
        ok = 0
        rejected = [(n, row, "; ".join(bad.get(n, ["annulé (tout ou rien)"]))) for n, row, _ in records]
        job.status = ImportJob.FAILED
    except Exception as e:
        ok = 0
        rejected = [(n, row, str(e)) for n, row, _ in records]
        job.status = ImportJob.FAILED
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=";")
    w.writerow(["Ligne"] + headers + ["Motif"])
    for n, row, reason in rejected:
        w.writerow([n] + [_csv_safe(c) for c in row] + [reason])
    job.report = buf.getvalue()
    job.rows_ok, job.rows_error = ok, len(rejected)
    job.finished_at = timezone.now()
    job.save()
    routine.last_run_at = timezone.now()
    routine.save(update_fields=["last_run_at"])
    emit("ADMIN", "routines", "create", obj=routine,
         label=f"Import « {routine.label} » : {ok} ligne(s) importée(s), {len(rejected)} rejetée(s)",
         response={"rows_ok": ok, "rows_error": len(rejected)}, status="SUCCESS" if job.status == ImportJob.DONE else "ERROR")
    return job


def cancel(job):
    if job.status not in (ImportJob.UPLOADED, ImportJob.VALIDATED):
        raise BusinessError("STATUS_INCOMPATIBLE")
    job.status = ImportJob.CANCELLED
    job.save(update_fields=["status"])


def _csv_safe(v):
    """Neutralise l'injection de formules (= + - @) dans les exports CSV."""
    s = "" if v is None else str(v)
    return "'" + s if s[:1] in ("=", "+", "-", "@") else s


def template_csv(routine):
    return ";".join(routine.header_list) + "\r\n"


@transaction.atomic
def export(routine, user):
    """Export CSV : même correspondance, en sens inverse."""
    from django.core.exceptions import PermissionDenied
    from django.db.models import Q
    from apps.transport.scope import all_branches
    if not user.is_active or routine.company_id!=user.company_id or not user.has_priv('ADMIN.routines.export_data'):
        raise PermissionDenied
    routine=ImportRoutine.objects.filter(pk=routine.pk,company=user.company).first()
    if routine is None:raise PermissionDenied
    privileges={'core_branch':'ADMIN.agences.export','core_currency':'ADMIN.devises.export',
                'ws_contact':'ADMIN.contacts.manage','std_routines':'ADMIN.routines.export_data'}
    if not user.has_priv(privileges.get(routine.main_table,'')):raise PermissionDenied
    target = targets.get(routine.main_table)
    if target is None:
        raise BusinessError("IMPORT_TARGET", table=routine.main_table)
    model = django_apps.get_model(target.model_label)
    mapping = mapping_for(routine)
    queryset=model.objects.filter(company=routine.company)
    if routine.main_table=='ws_contact':queryset=queryset.filter(Q(scope='PUBLIC')|Q(owner=user))
    if routine.main_table=='core_branch' and not all_branches(user):queryset=queryset.filter(pk__in=user.branches.all())
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=";")
    w.writerow([m.source_column for m in mapping])
    n = 0
    for obj in queryset:
        vals = []
        for m in mapping:
            fname = targets.resolve_field(target, m.target_field.split(".", 1)[-1])
            vals.append(_csv_safe(getattr(obj, fname, "")))
        w.writerow(vals)
        n += 1
    ExportJob.objects.create(routine=routine, rows=n, user=user)
    routine.last_run_at = timezone.now()
    routine.save(update_fields=["last_run_at"])
    event=emit("ADMIN", "routines", "export", obj=routine,user=user,company=routine.company,label=f"Export « {routine.label} » : {n} ligne(s)")
    if event is None:raise BusinessError('EXPORT_AUDIT')
    return buf.getvalue(), n


@transaction.atomic
def save_routine(routine, lines, is_new):
    """lines = [(colonne, champ, transformation)] ; vide -> généré depuis les en-têtes."""
    t = targets.get(routine.main_table)
    if t is not None:
        for col, champ, _tr in lines:
            fname = targets.resolve_field(t, champ.split(".", 1)[-1])
            if champ and fname not in t.fields:
                raise BusinessError("MAPPING_FIELD", field="fields", champ=champ)
    routine.save()
    routine.fields.all().delete()
    if not lines:
        lines = [(h, f"{routine.main_table}.{norm(h)}", "") for h in routine.header_list]
    for i, (col, champ, tr) in enumerate(lines):
        if col or champ:
            ImportRoutineField.objects.create(routine=routine, position=i, source_column=col, target_field=champ,
                                              transform=tr or "")
    emit("ADMIN", "routines", "create" if is_new else "edit", obj=routine, label=f"Routine {routine.label}")
    return routine
