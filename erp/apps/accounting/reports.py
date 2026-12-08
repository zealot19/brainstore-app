"""États comptables (§12) : relevé de compte, journal, grand livre, balance à six colonnes,
bilan et compte de résultat SYSCOHADA révisé. Calculés à la demande sur les écritures validées.

Chaque état renvoie un dictionnaire rendu par `accounting/report.html` :
{title, subtitle, meta: [(libellé, valeur)], tables: [{title?, columns, right, rows, foot}], csv: (en-têtes, lignes)}
où une ligne est une liste de cellules, ou {"gh": titre} (en-tête de groupe), ou {"st": cellules} (sous-total)."""
from datetime import date, timedelta

from django.db.models import Sum

from apps.accounting import services as S
from apps.accounting.models import Account, Entry, EntryLine, FiscalYear, Journal

CLASSES = {"1": "Ressources durables", "2": "Actif immobilisé", "3": "Stocks", "4": "Tiers", "5": "Trésorerie",
           "6": "Charges", "7": "Produits", "8": "Autres charges et produits (HAO)"}

REPORTS = [("releve", "Relevé de compte", "Les mouvements d'un compte avec le solde progressif."),
           ("journal", "Journal", "Les écritures d'un journal, ligne à ligne, avec leurs totaux."),
           ("grandlivre", "Grand livre", "Tous les mouvements, compte par compte, avec soldes progressifs."),
           ("balance", "Balance", "Balance à six colonnes : ouverture, mouvements, clôture."),
           ("bilan", "Bilan", "Actif et passif au format SYSCOHADA révisé."),
           ("resultat", "Compte de résultat", "Produits, charges et soldes intermédiaires de gestion.")]


def ds(v):
    """Solde signé → libellé « 1 000 D » / « 1 000 C »."""
    return f"{S.money(abs(v))} {'D' if v >= 0 else 'C'}" if v else "0"


def split(v):
    return (v, 0) if v >= 0 else (0, -v)


def _lines(company, d1, d2, branch=None, journal=None):
    qs = EntryLine.objects.filter(entry__company=company, entry__status=Entry.VALIDATED, entry__is_deleted=False,
                                  entry__date__range=(d1, d2)).select_related("entry__journal", "account")
    if branch:
        qs = qs.filter(entry__branch=branch)
    if journal:
        qs = qs.filter(entry__journal=journal)
    return qs.order_by("entry__date", "entry__number", "position")


def _prior(company, year, d1, branch=None, numbers=None):
    """Soldes avant `d1` dans l'exercice (à-nouveaux compris) + soldes initiaux de reprise."""
    bal = S.account_balances(company, date_to=d1 - timedelta(days=1), year=year, branch=branch) if d1 > year.start_date else {}
    out = {n: d - c for n, (d, c) in bal.items()}
    if not branch:
        for n, ob in S.opening_balances(company, year).items():
            out[n] = out.get(n, 0) + ob
    if numbers is not None:
        out = {n: v for n, v in out.items() if n in numbers}
    return out


def _head(title, sub):
    return {"title": title, "subtitle": sub, "meta": [], "tables": []}


def period_text(p):
    t = f"du {p['du']:%d/%m/%Y} au {p['au']:%d/%m/%Y}"
    return t + (f" · agence {p['branch'].code}" if p.get("branch") else "")


# ─── Relevé de compte (§12.1) ──────────────────────────────────────────────
def releve(company, p):
    acc = p.get("account")
    if acc is None:
        return None
    year = p["year"]
    prev = _prior(company, year, p["du"], p.get("branch"), {acc.number}).get(acc.number, 0)
    run = prev
    rows = [["", "", "", "Solde antérieur", *split(prev), ds(prev)]]
    td = tc = 0
    csv = []
    for l in _lines(company, p["du"], p["au"], p.get("branch")).filter(account=acc):
        run += l.debit - l.credit
        td, tc = td + l.debit, tc + l.credit
        e = l.entry
        rows.append([e.date.strftime("%d/%m/%Y"), e.number, e.journal.code, l.label or e.label, l.debit, l.credit, ds(run)])
        csv.append([e.date.isoformat(), e.number, e.journal.code, l.label or e.label, l.debit, l.credit, run])
    r = _head("Relevé de compte", f"{acc.number} · {acc.label} · {period_text(p)}")
    r["meta"] = [("Solde antérieur", ds(prev)), ("Mouvements débit", S.money(td)), ("Mouvements crédit", S.money(tc)),
                 ("Solde final", ds(run))]
    cols = ["Date", "Opération", "Journal", "Libellé", "Débit", "Crédit", "Solde"]
    r["tables"] = [{"columns": cols, "right": [4, 5, 6], "rows": rows,
                    "foot": ["Total des mouvements", "", "", f"{len(rows) - 1} ligne(s)", td, tc, ds(run)]}]
    r["csv"] = (cols, [["", "", "", "Solde antérieur", *split(prev), prev]] + csv)
    return r


# ─── Journal (§12.2) ───────────────────────────────────────────────────────
def journal(company, p):
    j = p.get("journal")
    rows, csv, td, tc, n, last = [], [], 0, 0, 0, None
    for l in _lines(company, p["du"], p["au"], p.get("branch"), j):
        e = l.entry
        if e.pk != last:
            rows.append({"gh": f"{e.date:%d/%m/%Y} · {e.journal_number or e.number} · {e.label}"})
            last, n = e.pk, n + 1
        rows.append([e.date.strftime("%d/%m/%Y"), e.journal_number or e.number, l.account.number, l.account.label,
                     l.label, l.debit, l.credit])
        csv.append([e.date.isoformat(), e.journal.code, e.journal_number, e.number, l.account.number, l.account.label,
                    l.label, l.debit, l.credit])
        td, tc = td + l.debit, tc + l.credit
    r = _head(f"Journal {j.code} · {j.label}" if j else "Journal général", f"{period_text(p)} · {n} écriture(s)")
    r["meta"] = [("Écritures", n), ("Total débit", S.money(td)), ("Total crédit", S.money(tc)),
                 ("Contrôle", "Équilibré ✓" if td == tc else f"Écart {S.money(abs(td - tc))}")]
    cols = ["Date", "Pièce", "Compte", "Intitulé", "Libellé", "Débit", "Crédit"]
    r["tables"] = [{"columns": cols, "right": [5, 6], "rows": rows, "foot": ["Total", "", "", "", "", td, tc]}]
    r["csv"] = (["Date", "Journal", "Pièce", "Opération", "Compte", "Intitulé", "Libellé", "Débit", "Crédit"], csv)
    return r


# ─── Grand livre (§12.3) ───────────────────────────────────────────────────
def grandlivre(company, p):
    year, cls, pre = p["year"], p.get("classe") or "", (p.get("prefixe") or "").strip()
    match = lambda n: (not cls or n.startswith(cls)) and (not pre or n.startswith(pre))  # noqa: E731
    prior = {n: v for n, v in _prior(company, year, p["du"], p.get("branch")).items() if match(n)}
    by_acc = {}
    for l in _lines(company, p["du"], p["au"], p.get("branch")):
        if match(l.account.number):
            by_acc.setdefault(l.account.number, []).append(l)
    labels = dict(Account.objects.filter(company=company, number__in=set(prior) | set(by_acc)).values_list("number", "label"))
    rows, csv, n = [], [], 0
    gd = gc = 0
    cols = ["Date", "Opération", "Journal", "Libellé", "Débit", "Crédit", "Solde"]
    for no in sorted(set(prior) | set(by_acc)):
        run = prior.get(no, 0)
        ls = by_acc.get(no, [])
        if not ls and not run:
            continue
        n += 1
        rows.append({"gh": f"{no} · {labels.get(no, '')}"})
        rows.append(["", "", "", "Solde d'ouverture", *split(run), ds(run)])
        d = c = 0
        for l in ls:
            run += l.debit - l.credit
            d, c = d + l.debit, c + l.credit
            e = l.entry
            rows.append([e.date.strftime("%d/%m/%Y"), e.number, e.journal.code, l.label or e.label, l.debit, l.credit, ds(run)])
            csv.append([no, e.date.isoformat(), e.number, e.journal.code, l.label or e.label, l.debit, l.credit, run])
        gd, gc = gd + d, gc + c
        rows.append({"st": [f"Total {no}", "", "", f"{len(ls)} mouvement(s)", d, c, ds(run)]})
    r = _head("Grand livre des comptes", f"{period_text(p)} · {n} compte(s)")
    r["meta"] = [("Comptes", n), ("Mouvements débit", S.money(gd)), ("Mouvements crédit", S.money(gc)),
                 ("Contrôle", "Équilibré ✓" if gd == gc else "Filtré")]
    r["tables"] = [{"columns": cols, "right": [4, 5, 6], "rows": rows, "foot": ["Total général", "", "", "", gd, gc, ""]}]
    r["csv"] = (["Compte", "Date", "Opération", "Journal", "Libellé", "Débit", "Crédit", "Solde"], csv)
    return r


# ─── Balance (§12.4) ───────────────────────────────────────────────────────
def balance_data(company, p):
    """{n° compte final: [ouverture signée, mouvements débit, mouvements crédit]}."""
    year = p["year"]
    data = {n: [v, 0, 0] for n, v in _prior(company, year, p["du"], p.get("branch")).items()}
    qs = EntryLine.objects.filter(entry__company=company, entry__status=Entry.VALIDATED, entry__is_deleted=False,
                                  entry__date__range=(p["du"], p["au"]))
    if p.get("branch"):
        qs = qs.filter(entry__branch=p["branch"])
    for row in qs.values("account__number", "entry__system_kind").annotate(d=Sum("debit"), c=Sum("credit")):
        x = data.setdefault(row["account__number"], [0, 0, 0])
        if row["entry__system_kind"] == "OPENING":  # les à-nouveaux de la période vont en ouverture
            x[0] += (row["d"] or 0) - (row["c"] or 0)
        else:
            x[1] += row["d"] or 0
            x[2] += row["c"] or 0
    return data


def balance(company, p):
    data = balance_data(company, p)
    mode, cls = p.get("mode") or "final", p.get("classe") or ""
    accounts = {a.number: a.label for a in Account.objects.filter(company=company)}
    if mode == "final":
        nodes = sorted(n for n in data)
    elif mode == "all":
        nodes = sorted(n for n in accounts if len(n) > 1)
    else:
        nodes = sorted(n for n in accounts if len(n) == int(mode))
    nodes = [n for n in nodes if not cls or n.startswith(cls)]

    def agg(prefix):
        o = d = c = 0
        for n, (oo, dd, cc) in data.items():
            if n.startswith(prefix):
                o, d, c = o + oo, d + dd, c + cc
        return o, d, c
    rows, T, CT, cur = [], [0] * 6, None, None
    cols = ["Compte", "Intitulé", "Ouverture débit", "Ouverture crédit", "Mouvements débit", "Mouvements crédit",
            "Solde débit", "Solde crédit"]
    csv = []

    def flush():
        if cur is not None:
            rows.append({"st": [f"Total classe {cur}", CLASSES.get(cur, ""), *CT]})
    shown = 0
    for n in nodes:
        o, d, c = agg(n) if mode != "final" else data[n]
        if not (o or d or c):
            continue
        if n[0] != cur:
            flush()
            cur = n[0]
            CT = [0] * 6
            # sous-total de classe : calculé sur les comptes finaux (pas de double compte des niveaux)
            co, cd, cc = agg(cur)
            CT = [*split(co), cd, cc, *split(co + cd - cc)]
            for i, v in enumerate(CT):
                T[i] += v
            rows.append({"gh": f"Classe {cur} · {CLASSES.get(cur, '')}"})
        vals = [*split(o), d, c, *split(o + d - c)]
        indent = " " * (len(n) - 2) * 2 if mode == "all" else ""
        rows.append([indent + n, accounts.get(n, "?"), *vals])
        csv.append([n, accounts.get(n, "?"), *vals])
        shown += 1
    flush()
    ok = T[0] == T[1] and T[2] == T[3] and T[4] == T[5]
    r = _head("Balance des comptes", f"{period_text(p)} · {shown} compte(s)")
    r["meta"] = [("Mouvements débit", S.money(T[2])), ("Mouvements crédit", S.money(T[3])),
                 ("Soldes débiteurs", S.money(T[4])), ("Contrôle", "Balance équilibrée ✓" if ok else "Écart (balance filtrée)")]
    r["tables"] = [{"columns": cols, "right": [2, 3, 4, 5, 6, 7], "rows": rows,
                    "foot": ["Total général", "Balance équilibrée ✓" if ok else "Écart", *T]}]
    r["csv"] = (cols, csv)
    r["landscape"] = True
    return r


# ─── Bilan (§12.5, annexe C) ───────────────────────────────────────────────
ASSET_LINES = [("AD", "Immobilisations incorporelles", ["20", "21"]), ("AI", "Terrains", ["22"]),
               ("AJ", "Bâtiments, installations techniques et agencements", ["23"]),
               ("AK", "Matériel, mobilier et actifs biologiques", ["24"]), ("AL", "Matériel de transport", ["245"]),
               ("AP", "Avances et acomptes versés sur immobilisations", ["25"]),
               ("AR", "Immobilisations financières", ["26", "27"])]


def _longest(n, rules):
    best, size = None, -1
    for rule in rules:
        for pre in rule[2]:
            if n.startswith(pre) and len(pre) > size:
                best, size = rule, len(pre)
    return best


def bilan(company, p):
    year, au = p["year"], p["au"]
    bal = S.full_balances(company, year, date_to=au, branch=p.get("branch"), exclude_closing=True)
    sol = {n: d - c for n, (d, c) in bal.items() if d != c}
    result = -sum(v for n, v in sol.items() if n[:1] in "678")
    A = {ref: [ref, lab, 0, 0] for ref, lab, _ in ASSET_LINES}
    cur = {"BB": ["BB", "Stocks et encours", 0, 0], "BH": ["BH", "Fournisseurs, avances versées", 0, 0],
           "BI": ["BI", "Clients", 0, 0], "BJ": ["BJ", "Autres créances", 0, 0]}
    tre = ["BS", "Banques, chèques postaux, caisse et assimilés", 0, 0]
    L = {"CA": ["CA", "Capital", 0], "CD": ["CD", "Réserves", 0], "CH": ["CH", "Report à nouveau (+ ou −)", 0],
         "CJ": ["CJ", "Résultat net de l'exercice (bénéfice + ou perte −)", result],
         "CL": ["CL", "Subventions d'investissement et provisions réglementées", 0],
         "DA": ["DA", "Emprunts et dettes financières diverses", 0], "DC": ["DC", "Provisions pour risques et charges", 0],
         "DH": ["DH", "Fournisseurs d'exploitation", 0], "DI": ["DI", "Clients, avances reçues", 0],
         "DJ": ["DJ", "Dettes fiscales et sociales", 0], "DK": ["DK", "Autres dettes", 0],
         "DT": ["DT", "Banques, crédits de trésorerie et découverts", 0]}
    for n, v in sol.items():
        c1, c2 = n[:1], n[:2]
        if c1 == "1":
            ref = {"10": "CA", "11": "CD", "12": "CH", "13": "CJ", "14": "CL", "15": "CL", "19": "DC"}.get(c2, "DA")
            L[ref][2] += -v
        elif c1 == "2":
            if c2 in ("28", "29"):  # amortissements / dépréciations : 28k, 29k ↔ immobilisations 2k
                rule = _longest("2" + n[2:], ASSET_LINES) or ASSET_LINES[-1]
                A[rule[0]][3] += -v
            else:
                rule = _longest(n, ASSET_LINES) or ASSET_LINES[-1]
                A[rule[0]][2] += v
        elif c1 == "3":
            cur["BB"][3 if c2 == "39" else 2] += -v if c2 == "39" else v
        elif c1 == "4":
            if c2 == "49":
                cur["BI" if n.startswith("491") else "BJ"][3] += -v
            elif v > 0:
                cur["BH" if c2 == "40" else "BI" if c2 == "41" else "BJ"][2] += v
            else:
                L["DH" if c2 == "40" else "DI" if c2 == "41" else "DJ" if c2 in ("42", "43", "44") else "DK"][2] += -v
        elif c1 == "5":
            if c2 == "59":
                tre[3] += -v
            elif v > 0:
                tre[2] += v
            else:
                L["DT"][2] += -v
    alines = list(A.values())
    AZ = ["AZ", "TOTAL ACTIF IMMOBILISÉ", sum(x[2] for x in alines), sum(x[3] for x in alines)]
    clines = list(cur.values())
    BK = ["BK", "TOTAL ACTIF CIRCULANT", sum(x[2] for x in clines), sum(x[3] for x in clines)]
    BT = ["BT", "TOTAL TRÉSORERIE-ACTIF", tre[2], tre[3]]
    BZ = ["BZ", "TOTAL GÉNÉRAL", AZ[2] + BK[2] + BT[2], AZ[3] + BK[3] + BT[3]]
    cp = [L[k] for k in ("CA", "CD", "CH", "CJ", "CL")]
    CP = ["CP", "TOTAL CAPITAUX PROPRES ET RESSOURCES ASSIMILÉES", sum(x[2] for x in cp)]
    df = [L["DA"], L["DC"]]
    DF = ["DF", "TOTAL RESSOURCES STABLES", CP[2] + sum(x[2] for x in df)]
    dp = [L[k] for k in ("DH", "DI", "DJ", "DK")]
    DP = ["DP", "TOTAL PASSIF CIRCULANT", sum(x[2] for x in dp)]
    DT = ["DT", "TOTAL TRÉSORERIE-PASSIF", L["DT"][2]]
    DZ = ["DZ", "TOTAL GÉNÉRAL", DF[2] + DP[2] + DT[2]]
    net = BZ[2] - BZ[3]
    ok = net == DZ[2]
    arow = lambda x: [x[0], x[1], x[2], x[3], x[2] - x[3]]  # noqa: E731
    arows = [arow(x) for x in alines] + [{"st": arow(AZ)}] + [arow(x) for x in clines] + [{"st": arow(BK)}] + \
        [arow(tre), {"st": arow(BT)}]
    prow = lambda x: [x[0], x[1], x[2]]  # noqa: E731
    prows = [prow(x) for x in cp] + [{"st": prow(CP)}] + [prow(x) for x in df] + [{"st": prow(DF)}] + \
        [prow(x) for x in dp] + [{"st": prow(DP)}, {"st": prow(DT)}]
    r = _head(f"Bilan au {au:%d/%m/%Y}", f"SYSCOHADA révisé · exercice {year.year}"
              + (f" · agence {p['branch'].code}" if p.get("branch") else ""))
    r["meta"] = [("Total actif net", S.money(net)), ("Total passif", S.money(DZ[2])), ("Résultat", S.money(result)),
                 ("Contrôle", "Équilibré ✓" if ok else f"Écart {S.money(net - DZ[2])}")]
    r["tables"] = [{"title": "Actif", "columns": ["Réf.", "Actif", "Brut", "Amort. / dépréc.", "Net"], "right": [2, 3, 4],
                    "rows": arows, "foot": arow(BZ)},
                   {"title": "Passif", "columns": ["Réf.", "Passif", "Net"], "right": [2], "rows": prows, "foot": prow(DZ)}]
    r["side_by_side"] = True
    r["csv"] = (["Réf", "Poste", "Brut", "Amort", "Net"],
                [arow(x) for x in alines + [AZ] + clines + [BK, tre, BT, BZ]] +
                [[x[0], x[1], "", "", x[2]] for x in cp + [CP] + df + [DF] + dp + [DP, DT, DZ]])
    r["ok"], r["result"], r["net"] = ok, result, net
    return r


# ─── Compte de résultat (§12.6, annexe C) ──────────────────────────────────
P, C = "+", "−"
RESULT_LINES = [
    ("TA", "Ventes de marchandises", ["701"], P), ("TB", "Ventes de produits fabriqués", ["702", "703", "704"], P),
    ("TC", "Travaux, services vendus", ["705", "706"], P), ("TD", "Produits accessoires", ["707"], P),
    ("TE", "Production stockée (ou déstockage)", ["73"], P), ("TF", "Production immobilisée", ["72"], P),
    ("TG", "Subventions d'exploitation", ["71"], P), ("TH", "Autres produits", ["75", "70", "7"], P),
    ("TI", "Transferts de charges d'exploitation", ["781"], P),
    ("RA", "Achats de marchandises", ["601"], C), ("RB", "Variation de stocks de marchandises", ["6031"], C),
    ("RC", "Achats de matières premières et fournitures liées", ["602"], C),
    ("RD", "Variation de stocks de matières premières", ["6032"], C),
    ("RE", "Autres achats", ["604", "605", "608", "6033", "60"], C), ("RG", "Transports", ["61"], C),
    ("RH", "Services extérieurs", ["62", "63"], C), ("RI", "Impôts et taxes", ["64"], C),
    ("RJ", "Autres charges", ["65", "6"], C), ("RK", "Charges de personnel", ["66"], C),
    ("TJ", "Reprises d'amortissements, provisions et dépréciations", ["791", "798", "799", "79"], P),
    ("RL", "Dotations aux amortissements, provisions et dépréciations", ["681", "691", "68", "69"], C),
    ("TK", "Revenus financiers et assimilés", ["77"], P), ("TL", "Reprises de provisions financières", ["797"], P),
    ("TM", "Transferts de charges financières", ["787", "78"], P), ("RM", "Frais financiers et charges assimilées", ["67"], C),
    ("RN", "Dotations aux provisions financières", ["697", "687"], C),
    ("TN", "Produits des cessions d'immobilisations", ["82"], P), ("TO", "Autres produits HAO", ["84", "86", "88", "8"], P),
    ("RO", "Valeurs comptables des cessions d'immobilisations", ["81"], C),
    ("RP", "Autres charges HAO", ["83", "85"], C), ("RQ", "Participation des travailleurs", ["87"], C),
    ("RS", "Impôts sur le résultat", ["89"], C)]
TOTALS = {"XB": "CHIFFRE D'AFFAIRES", "XC": "VALEUR AJOUTÉE", "XD": "EXCÉDENT BRUT D'EXPLOITATION",
          "XE": "RÉSULTAT D'EXPLOITATION", "XF": "RÉSULTAT FINANCIER", "XG": "RÉSULTAT DES ACTIVITÉS ORDINAIRES",
          "XH": "RÉSULTAT HORS ACTIVITÉS ORDINAIRES", "XI": "RÉSULTAT NET"}
LAYOUT = ["TA", "TB", "TC", "TD", "XB", "TE", "TF", "TG", "TH", "TI", "RA", "RB", "RC", "RD", "RE", "RG", "RH", "RI", "RJ",
          "XC", "RK", "XD", "TJ", "RL", "XE", "TK", "TL", "TM", "RM", "RN", "XF", "XG", "TN", "TO", "RO", "RP", "XH", "RQ", "RS",
          "XI"]


def result_values(company, year, au, branch=None):
    bal = S.full_balances(company, year, date_to=au, branch=branch, exclude_closing=True)
    v = {ref: 0 for ref, *_ in RESULT_LINES}
    for n, (d, c) in bal.items():
        if n[:1] not in "678" or d == c:
            continue
        rule = _longest(n, RESULT_LINES)
        if rule is None:
            continue
        v[rule[0]] += (c - d) if rule[3] == P else (d - c)
    v["XB"] = v["TA"] + v["TB"] + v["TC"] + v["TD"]
    v["XC"] = v["XB"] + v["TE"] + v["TF"] + v["TG"] + v["TH"] + v["TI"] - sum(
        v[k] for k in ("RA", "RB", "RC", "RD", "RE", "RG", "RH", "RI", "RJ"))
    v["XD"] = v["XC"] - v["RK"]
    v["XE"] = v["XD"] + v["TJ"] - v["RL"]
    v["XF"] = v["TK"] + v["TL"] + v["TM"] - v["RM"] - v["RN"]
    v["XG"] = v["XE"] + v["XF"]
    v["XH"] = v["TN"] + v["TO"] - v["RO"] - v["RP"]
    v["XI"] = v["XG"] + v["XH"] - v["RQ"] - v["RS"]
    return v


def resultat(company, p):
    year, au = p["year"], p["au"]
    v = result_values(company, year, au, p.get("branch"))
    labels = {ref: (lab, sign) for ref, lab, _, sign in RESULT_LINES}
    rows, csv = [], []
    for ref in LAYOUT:
        if ref in TOTALS:
            rows.append({"st": [ref, TOTALS[ref], "", v[ref]]})
            csv.append([ref, TOTALS[ref], "", v[ref]])
        else:
            lab, sign = labels[ref]
            rows.append([ref, lab, sign, v[ref]])
            csv.append([ref, lab, sign, v[ref]])
    r = _head("Compte de résultat", f"SYSCOHADA révisé · du {year.start_date:%d/%m/%Y} au {au:%d/%m/%Y}"
              + (f" · agence {p['branch'].code}" if p.get("branch") else ""))
    margin = f"{v['XI'] / v['XB'] * 100:.1f} %".replace(".", ",") if v["XB"] else "—"
    r["meta"] = [("Chiffre d'affaires", S.money(v["XB"])), ("Valeur ajoutée", S.money(v["XC"])), ("EBE", S.money(v["XD"])),
                 ("Résultat net", S.money(v["XI"])), ("Marge nette", margin)]
    r["tables"] = [{"columns": ["Réf.", "Libellé", "", f"Exercice {year.year}"], "right": [3], "rows": rows, "foot": None}]
    r["csv"] = (["Réf", "Libellé", "Signe", "Montant"], csv)
    r["values"] = v
    return r


BUILDERS = {"releve": releve, "journal": journal, "grandlivre": grandlivre, "balance": balance, "bilan": bilan,
            "resultat": resultat}
