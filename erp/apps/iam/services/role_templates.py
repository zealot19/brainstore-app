"""Modèles de profils : rôles opérationnels prêts à l'emploi (onboarding d'une société).

Chaque modèle liste, par module, les fonctions et privilèges accordés (« * » = tous les privilèges
de la fonction). Seuls les modules installés et les codes présents au catalogue sont retenus :
un modèle s'adapte donc aux modules activés. La portée (agences) reste à affecter sur l'utilisateur."""
from apps.tenancy import db as transaction

from apps.iam.models import FunctionCatalog, ModuleCatalog, Profile
from apps.iam.services.privileges import profile_tree, save_profile_tree, tree_codes

ALL = "*"
READ = ["read"]

TEMPLATES = [
    ("GUICHETIER", "Agent de billetterie",
     "Vend et réserve les billets, enregistre les bagages, ouvre et ferme sa caisse. Portée : son agence.",
     {"BOOKING": {"voyages": READ, "vente": ALL, "billets": ["read", "pay", "board", "noshow", "change", "reprint"],
                  "bagages": ["read", "create", "load"], "fidelite": ["read", "create"], "macaisse": ALL,
                  "demandes": ["read", "answer"]}}),
    ("CAISSIER CENTRAL", "Caissier central",
     "Contrôle et solde les sessions des guichets, passe les opérations de caisse. Portée : son agence.",
     {"BOOKING": {"sessions": ["read", "settle"], "operations": ["read", "create", "validate"],
                  "tresoreries": ["read", "count"], "demandes": ["read", "create", "file"], "statistique": READ}}),
    ("AGENT COLIS", "Agent colis",
     "Enregistre et expédie les colis ; à l'arrivée, réceptionne, remet et encaisse. Portée : son agence "
     "(les colis à destination de ses gares sont visibles).",
     {"BOOKING": {"voyages": READ, "typescolis": READ, "colis": ["read", "create", "edit", "ship", "receive", "deliver", "incident"],
                  "bagages": ["read", "withdraw"], "macaisse": ALL}}),
    ("EXPLOITATION", "Exploitation (départs)",
     "Planifie les voyages, fait le contrôle avant départ, démarre et clôture les voyages. Portée : toutes les agences.",
     {"BOOKING": {"voyages": ["read", "create", "edit", "delay", "start", "suspend", "arrive", "transfer", "manifest"],
                  "controle": ["read", "check"], "planification": ["read", "create", "edit", "generate"],
                  "vehicules": READ, "documents": READ, "personnels": READ, "trajets": READ, "portee": ALL}}),
    ("CHEF D'AGENCE", "Chef d'agence",
     "Supervise l'agence : voyages, contrôle, documents des véhicules, équipages, sessions et statistiques ; "
     "approuve les annulations et rembourse depuis sa propre caisse. Portée : son agence.",
     {"BOOKING": {"voyages": ALL, "controle": ALL, "vehicules": ["read", "edit"], "documents": ALL, "personnels": ALL,
                  "pannes": ALL, "billets": ["read", "cancel", "refund"], "colis": ["read", "cancel"],
                  "bagages": ["read", "cancel"], "sessions": READ, "macaisse": ALL,
                  "demandes": ALL, "statistique": ALL}}),
    ("COMMERCIAL", "Commercial / vendeur boutique",
     "Clients, devis et factures de vente, point de vente, encaissements clients.",
     {"BUSINESS": {"tableau_de_bord": READ, "clients": ["read", "create", "edit", "print"], "articles": READ,
                   "ventes": ["read", "create", "edit", "print", "validate", "convert"],
                   "point_de_vente": ["sell", "credit", "reprint", "close_day"], "reglements": ["read", "create", "print"],
                   "caisses": ["read", "open_close", "count"]}}),
    ("ACHETEUR", "Acheteur",
     "Fournisseurs et chaîne d'achat (commande → livraison → facture). Ne paie pas : les paiements "
     "relèvent de la finance.",
     {"BUSINESS": {"tableau_de_bord": READ, "fournisseurs": ["read", "create", "edit", "print"],
                   "articles": ["read", "purchase_prices"], "magasins": READ,
                   "achats": ["read", "create", "edit", "print", "validate", "convert", "attach"]}}),
    ("MAGASINIER", "Magasinier",
     "Entrées, sorties, transformations et inventaires du stock ; réceptionne les commandes fournisseurs et "
     "livre les commandes clients (bons de livraison et retours).",
     {"BUSINESS": {"articles": READ, "magasins": READ, "inventaire": ALL, "achats": READ, "ventes": READ}}),
    ("RESPONSABLE RH", "Responsable RH",
     "Dossiers du personnel, contrats, congés, absences, missions et préparation de la paie (simulation). "
     "Portée : toutes les agences.",
     {"HRPAYROLL": {"tableau_de_bord": READ, "departements": ALL, "postes": ALL, "types_contrat": READ,
                    "personnel": ALL, "personnel_employe": ALL, "exterieurs": ALL, "stagiaires": ALL, "conges": ALL,
                    "absences": ALL, "suspensions": ALL, "jours_non_ouvrables": ALL, "missions": ALL,
                    "formations": ALL, "promotions": ALL, "transferts": ALL, "elements_de_paie": ALL,
                    "prets_avances": ["read", "create", "edit"], "salaires": ["read", "simulate", "payslip"],
                    "rapports": READ, "portee": ALL}}),
    ("COMPTABLE", "Comptable",
     "Imports et écritures comptables, états financiers ; prépare les ordres de paiement de la paie. "
     "Portée : toutes les agences.",
     {"ACCOUNTING": {"tableau_de_bord": READ, "exercices": READ, "plan_comptable": ["read", "create", "edit", "export", "print"],
                     "journaux": ["read", "export", "print"], "modeles": READ,
                     "ecritures": ["read", "create", "edit", "validate", "reverse", "attach", "export", "print"],
                     "transactions": ALL, "etats_financiers": ALL},
      "HRPAYROLL": {"paiements": ["read", "create", "edit", "generate", "print"], "rapports": ALL, "portee": ALL}}),
    ("RESPONSABLE FINANCIER", "Responsable financier",
     "Valide les paiements (paie, fournisseurs), gère banques et caisses, rapproche les relevés. "
     "Portée : toutes les agences.",
     {"HRPAYROLL": {"paiements": ["read", "validate", "invalidate", "print", "export"], "portee": ALL},
      "BUSINESS": {"reglements": ALL, "banques": ALL, "caisses": ["read", "count", "statement"],
                   "operations_diverses": ["read", "create", "validate"], "statistiques": ["read", "tresorerie", "reglements"]},
      "BOOKING": {"tresoreries": READ, "operations": ["read", "validate"], "portee": ALL}}),
    ("DIRECTION", "Direction générale",
     "Consultation de tous les tableaux de bord et statistiques ; approuve les bulletins de paie (ne les paie pas). "
     "Portée : toutes les agences.",
     {"BOOKING": {"voyages": READ, "billets": READ, "colis": READ, "sessions": READ, "statistique": ALL, "portee": ALL},
      "BUSINESS": {"tableau_de_bord": READ, "statistiques": ALL},
      "HRPAYROLL": {"tableau_de_bord": READ, "salaires": ["read", "validate", "payslip"], "rapports": ALL, "portee": ALL},
      "ACCOUNTING": {"tableau_de_bord": READ, "etats_financiers": ALL}}),
]


def installed_modules(company):
    from apps.iam.services.privileges import _module_status
    return {code for code, status in _module_status(company.pk).items() if status != "UNINSTALLED"}


def build_tree(spec, modules):
    """Arborescence {modules, functions, privileges} limitée aux modules installés et au catalogue."""
    tree = {"modules": [], "functions": {}, "privileges": {}}
    for m, funcs in spec.items():
        if m not in modules:
            continue
        cat = {f.code: f for f in FunctionCatalog.objects.filter(module_code=m, code__in=funcs, is_active=True)
               .prefetch_related("privileges")}
        for code, wanted in funcs.items():
            f = cat.get(code)
            if f is None:
                continue
            codes = [p.code for p in f.privileges.all() if p.is_active and (wanted == ALL or p.code in wanted)]
            if not codes:
                continue
            tree["functions"].setdefault(m, []).append(code)
            tree["privileges"][f"{m}/{code}"] = codes
        if m in tree["functions"]:
            tree["modules"].append(m)
    return tree


def merge_trees(a, b):
    """Union de deux arborescences : rien de ce qui est déjà accordé n'est retiré."""
    out = {"modules": sorted(set(a["modules"]) | set(b["modules"])), "functions": {}, "privileges": {}}
    for t in (a, b):
        for m, fs in t["functions"].items():
            out["functions"].setdefault(m, set()).update(fs)
        for k, ps in t["privileges"].items():
            out["privileges"].setdefault(k, set()).update(ps)
    out["functions"] = {m: sorted(fs) for m, fs in out["functions"].items()}
    out["privileges"] = {k: sorted(ps) for k, ps in out["privileges"].items()}
    return out


def _rows(tree, only=None):
    """[(module, fonction, [libellés])] d'une arborescence (limitée aux codes « only » si fourni)."""
    names = dict(ModuleCatalog.objects.values_list("code", "name"))
    rows = []
    for m in tree["modules"]:
        funcs = {f.code: f for f in FunctionCatalog.objects.filter(module_code=m, code__in=tree["functions"].get(m, []))
                 .prefetch_related("privileges")}
        for fc in tree["functions"].get(m, []):
            granted = [p for p in tree["privileges"].get(f"{m}/{fc}", []) if only is None or f"{m}.{fc}.{p}" in only]
            if granted and fc in funcs:
                rows.append((names.get(m, m), funcs[fc].label,
                             [p.label for p in funcs[fc].privileges.all() if p.code in granted]))
    return rows


def preview(company):
    """Modèles disponibles avec l'aperçu des droits accordés et, pour un profil existant du même nom,
    les droits du modèle qui lui manquent."""
    modules = installed_modules(company)
    existing = {p.name: p for p in Profile.objects.filter(company=company)}
    out = []
    for code, name, desc, spec in TEMPLATES:
        tree = build_tree(spec, modules)
        rows = _rows(tree)
        if not rows:
            continue
        item = {"code": code, "name": name, "description": desc, "exists": code in existing, "rows": rows,
                "missing": [], "missing_count": 0}
        if code in existing:
            missing = tree_codes(tree) - tree_codes(profile_tree(existing[code]))
            item.update(missing=_rows(tree, missing), missing_count=len(missing))
        out.append(item)
    return out


@transaction.atomic
def create_from_templates(company, codes, user):
    """Crée les profils des modèles choisis (un profil existant du même nom est laissé intact)."""
    from apps.iam.services.profiles import save_profile
    modules = installed_modules(company)
    created = []
    for code, name, desc, spec in TEMPLATES:
        if code not in codes or Profile.objects.filter(company=company, name=code).exists():
            continue
        tree = build_tree(spec, modules)
        if not tree["modules"]:
            continue
        p = save_profile(Profile(company=company, name=code, description=f"{name} — {desc}"), True)
        save_profile_tree(p, tree, user)
        created.append(p)
    return created


@transaction.atomic
def complete_from_templates(company, codes, user):
    """Ajoute aux profils existants du même nom les droits du modèle qui leur manquent.
    Additif : les droits personnalisés déjà accordés sont conservés. Renvoie [(profil, nb ajoutés)]."""
    modules = installed_modules(company)
    done = []
    for code, name, desc, spec in TEMPLATES:
        p = Profile.objects.filter(company=company, name=code).first() if code in codes else None
        if p is None:
            continue
        tree = build_tree(spec, modules)
        if not tree_codes(tree) - tree_codes(profile_tree(p)):
            continue
        diff = save_profile_tree(p, merge_trees(profile_tree(p), tree), user)
        done.append((p, len(diff["added"])))
    return done
