"""Compose separate task-led FR/EN sources and a traceable coverage matrix.

Run from any directory with the ERP Python environment. It only reads source
metadata and translation files; it does not connect to the application database.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ERP = HERE.parents[2]
sys.path.insert(0, str(ERP))
from django.conf import settings
if not settings.configured:
    settings.configure(BASE_DIR=ERP)
from apps.ui.i18n import Translator

locale = json.loads((ERP / "locale/en.json").read_text())
EN = Translator(locale["exact"], locale["patterns"], "en")
INVENTORY = json.loads((HERE / "screen_inventory.json").read_text())
SCREENS = {s["id"]: s for s in INVENTORY["screens"]}
FIELD_SCREENS = SCREENS | {s["id"]: s for s in json.loads((HERE / "settings_inventory.json").read_text())}
MENUS = {m["id"]: m["label"] for m in INVENTORY["menus"]}
GUIDES = {
    "01-prise-en-main": ("Espace personnel et premiers jours", "Personal workspace and first days", "ADMIN"),
    "02-administration": ("Pilotis · Administrer les postes et les accès", "Pilotis · Manage workspaces and access", "ADMIN"),
    "03-transport": ("Transvia · Faire fonctionner une agence", "Transvia · Run a transport branch", "BOOKING"),
    "04-commerce": ("Mercantis · Acheter, vendre et gérer le stock", "Mercantis · Buy, sell and manage stock", "BUSINESS"),
    "05-rh-paie": ("Talencia · Gérer les salariés et leur paie", "Talencia · Manage employees and payroll", "HRPAYROLL"),
    "06-comptabilite": ("Equilibra · Tenir et contrôler les comptes", "Equilibra · Keep and review the accounts", "ACCOUNTING"),
}
FREQUENCIES = {
    "daily": ("Au quotidien", "Daily work"),
    "monthly": ("Fin de journée ou de période", "End of day or period"),
    "occasional": ("Quand la situation se présente", "When needed"),
    "setup": ("Préparer les données nécessaires", "Prepare the required data"),
}
ROLES = {
    "ADMIN": ("Administrateur habilité", "Authorized administrator"),
    "BOOKING": ("Responsable d'exploitation ou agent habilité", "Operations manager or authorized agent"),
    "BUSINESS": ("Responsable commercial ou gestionnaire habilité", "Business manager or authorized clerk"),
    "HRPAYROLL": ("Responsable RH ou paie habilité", "Authorized HR or payroll officer"),
    "ACCOUNTING": ("Comptable habilité", "Authorized accountant"),
}
MANUAL_EN = {
    "Celui qui a validé les bulletins d'un mois ne peut pas valider leur paiement.": "The person who validated a month's payslips cannot validate their payment.",
    "Droit spécifique, tracé.": "Requires a specific permission and leaves an audit trace.",
    "La plus petite priorité gagne, puis le début le plus récent.": "The lowest priority number wins, then the most recent start date.",
    "Le bloc {0000} est remplacé par le numéro.": "The {0000} block is replaced with the number.",
    "Les données actuelles seront remplacées par celles de cette sauvegarde. Une sauvegarde de sécurité est créée avant. Le module sera indisponible pendant l'opération. Saisissez le nom du module pour confirmer.": "Current data will be replaced with this backup. A safety backup is created first. The module is unavailable during the operation. Enter the module name to confirm.",
    "Les points requis seront déduits ; vendez ensuite le billet en mode Gratuit.": "The required points will be deducted; then sell the ticket in Free mode.",
    "Moyenne de l'assiette SALCONGE des bulletins clôturés ; à défaut d'historique, salaire actuel.": "Average SALCONGE base from closed payslips; current salary is used when no history exists.",
    "Obligatoire pour un chauffeur (type ou poste historique).": "Required for a driver (type or legacy position).",
    "Réinitialiser les points ?": "Reset points?",
    "Un salaire inférieur au minimum catégoriel est bloquant.": "A salary below the category minimum blocks the operation.",
    "Variables : SALBASE, SALBRUT, SALIMP, SALCNPS, CNPS_SAL, ANCIENNETE, ENFANTS, JOURS_PAYES, MOIS, ANNEE, p., bareme(code, x), Math.min/max/floor/ceil/round.": "Variables: SALBASE, SALBRUT, SALIMP, SALCNPS, CNPS_SAL, ANCIENNETE, ENFANTS, JOURS_PAYES, MOIS, ANNEE, p., bareme(code, x), Math.min/max/floor/ceil/round.",
    "Vide : utiliser le retard toléré en minutes.": "Blank: use the tolerated delay in minutes.",
}


def narrative(text, lang, ctx=""):
    """Translate explanatory prose separately from exact interface commands."""
    return MANUAL_EN.get(text, tr(text, lang, ctx)) if lang == "en" else text


def tr(text, lang, ctx=""):
    if lang != "en":
        return text
    result = EN(text, (ctx,) if ctx else ())
    if result == text and "’" in text:
        result = EN(text.replace("’", "'"), (ctx,) if ctx else ())
    return result


def pair(fr, en):
    return {"fr": fr, "en": en}


def path_for(s, lang):
    menu = MENUS.get(s.get("menu", ""), "")
    if not menu:
        entry = next((e for e in INVENTORY["entries"] if e["id"] == s["id"]), None)
        menu = MENUS.get(entry["menu"], "") if entry else ""
    return " › ".join(tr(t, lang, s.get("i18n_ctx", "")) for t in [menu, s["title"]] if t)


def field_instruction(f, s, lang):
    """Explain every field, including conditional requirements and valid choices."""
    name, typ, hint = f["name"], f["type"], f.get("hint", {})
    if f.get("disabled"):
        return "Valeur imposée par le système ; ne peut pas être modifiée ici." if lang == "fr" else "System-enforced value; cannot be changed here."
    choose = "Choisissez" if lang == "fr" else "Choose"
    initial = f.get("initial", "")
    if typ in ("ModelChoiceField", "ModelMultipleChoiceField"):
        msg = ("Sélectionnez l'élément existant correspondant à votre pièce ; plusieurs choix sont possibles." if typ == "ModelMultipleChoiceField" else "Sélectionnez l'élément existant correspondant à votre pièce.") if lang == "fr" else ("Select the existing records matching your source; multiple selections are allowed." if typ == "ModelMultipleChoiceField" else "Select the existing record matching your source.")
    elif f.get("choices"):
        choices = [tr(b, lang, s.get("i18n_ctx", "")) for a, b in f["choices"] if a != ""]
        msg = choose + " : " + ", ".join(choices) + "."
    elif typ in ("BooleanField", "NullBooleanField"):
        msg = "Activez seulement si cette règle s'applique ; laissez désactivé sinon." if lang == "fr" else "Switch on only when this rule applies; otherwise leave it off."
    elif name in ("phone", "phone1", "work_phone") or name.endswith("_phone"):
        msg = "Saisissez 8 à 15 chiffres ; exemple : 699000001." if lang == "fr" else "Enter 8 to 15 digits; example: 699000001."
    elif "email" in name:
        msg = "Saisissez l'adresse professionnelle utilisée ; exemple : aline.nana@amour-mezam.example." if lang == "fr" else "Enter the work address used; example: aline.nana@amour-mezam.example."
    elif "password" in name:
        msg = "Saisissez un mot de passe individuel conforme à la politique ; ne réutilisez pas un mot de passe partagé." if lang == "fr" else "Enter an individual password that meets policy; do not reuse a shared password."
    elif typ == "DateField":
        msg = "Utilisez le calendrier pour la date du justificatif ; exemple : 15/12/2026." if lang == "fr" else "Use the calendar for the source document date; example: 15/12/2026."
    elif typ == "TimeField":
        msg = "Saisissez l'heure locale prévue ; exemple : 09:00." if lang == "fr" else "Enter the planned local time; example: 09:00."
    elif typ in ("IntegerField", "DecimalField", "FloatField"):
        unit = hint.get("unit", "")
        msg = ("Saisissez le nombre approuvé" if lang == "fr" else "Enter the approved number") + (f" ({unit})" if unit else "") + "."
        if initial and len(initial) < 24:
            msg += (" Valeur proposée : " if lang == "fr" else " Suggested value: ") + initial + "."
        if f.get("min_value") is not None and abs(f["min_value"]) < 10**12:
            msg += (" Minimum : " if lang == "fr" else " Minimum: ") + str(f["min_value"]) + "."
    elif name in ("code", "ref", "number"):
        msg = "Utilisez un code unique conforme à votre numérotation ; recherchez d'abord un doublon." if lang == "fr" else "Use a unique code following your numbering scheme; search for a duplicate first."
    elif name in ("name", "label", "display_name", "full_name"):
        msg = "Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres." if lang == "fr" else "Enter the description from the approved source or decision; it must distinguish this record from others."
    elif "gl_account" in name:
        msg = "Indiquez le compte approuvé du plan comptable ; caisse en classe 57, banque en classe 52." if lang == "fr" else "Enter the approved ledger account; cash accounts use class 57, bank accounts class 52."
    elif typ == "JSONField":
        msg = "Saisissez un objet JSON validé par l'administrateur ; {} signifie un objet vide, pas une règle métier." if lang == "fr" else "Enter an administrator-approved JSON object; {} means an empty object, not a business rule."
    else:
        msg = "Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante." if lang == "fr" else "Copy the value from the source document or approved setup sheet; do not invent missing data."
    help_text = re.sub(r"<[^>]*>", "", hint.get("help", "") or f.get("help", ""))
    if help_text:
        msg += " " + narrative(help_text, lang, s.get("i18n_ctx", ""))
    cond = hint.get("show_if", "")
    if cond and "=" in cond:
        key, vals = cond.split("=", 1)
        trigger = next((v for v in s["fields"] if v["name"] == key), None)
        if trigger:
            labels = dict(trigger.get("choices", []))
            condition = tr(trigger["label"], lang) + " = " + "/".join(tr(labels.get(v, v), lang) for v in vals.split("|"))
            msg += (" Visible lorsque " if lang == "fr" else " Shown when ") + condition + "."
    return msg


def reference_task(s):
    key = "REF-" + s["id"]
    fields = s.get("fields", [])
    title = pair("Ajouter : " + s["title"], "Add: " + tr(s["title"], "en", s.get("i18n_ctx", "")))
    steps = [pair(f"Ouvrez **{path_for(s, 'fr')}**.", f"Open **{path_for(s, 'en')}**."),
             pair("Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.", "Search for the name or code to check that the record does not exist."),
             pair(f"Cliquez sur **{s['new_label']}**.", f"Click **{tr(s['new_label'], 'en')}**.")]
    panes = s.get("steps") or [("", [f["name"] for f in fields])]
    for i, (pane, names) in enumerate(panes):
        label = f" **{pane}**" if pane else ""
        label_en = f" **{tr(pane, 'en')}**" if pane else ""
        steps.append(pair(f"Renseignez les champs de l'étape{label} à l'aide du tableau de saisie ci-dessous.", f"Complete the fields in step{label_en} using the entry table below."))
        if i < len(panes) - 1:
            steps.append(pair("Cliquez sur **Suivant**.", "Click **Next**."))
    # Courier registration and backup requests have dedicated commit labels.
    save = "Enregistrer & encaisser" if s["id"] in ("bk-bagages", "bk-colis") else "Créer"
    steps += [pair(f"Cliquez une seule fois sur **{save}**.", f"Click **{tr(save, 'en')}** once."),
              pair("Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.", "Find the record in the list and open **Detail** to review the saved values.")]
    return dict(id=key, title=title, role=pair(*ROLES[s["module"]]), frequency="setup",
        goal=pair(f"Enregistrer une nouvelle fiche de {s['title']} utilisable dans vos opérations.", f"Register a new {tr(s['title'], 'en')} record for your operations."),
        before=pair(f"Votre profil permet de consulter et créer {s['title']}. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.", f"Your profile can view and create {tr(s['title'], 'en')}. Have the approved source sheet and selection records ready; an empty list may require a reference record first."),
        steps=steps,
        result=pair("La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.", "The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks."),
        trouble=pair("Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.", "Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account."),
        covers=[s["id"] + ":create"], field_screen=s["id"])


def transition_task(s, a):
    """Only direct status changes: custom forms and money workflows are authored separately."""
    labels = dict(s.get("status_choices", []))
    states = [str(labels.get(v, ("Actif" if v else "Inactif") if isinstance(v, bool) else v)) for v in (a.get("from_states") or [])]
    task_id = "ACT-" + s["id"] + "-" + a["id"]
    steps = [pair(f"Ouvrez **{path_for(s, 'fr')}**.", f"Open **{path_for(s, 'en')}**."),
             pair("Recherchez la référence exacte de l'élément concerné.", "Search for the exact reference of the affected record."),
             pair("Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.", "Open **Detail** and check identity, branch and status."),
             pair("Ouvrez **Actions**.", "Open **Actions**."),
             pair(f"Cliquez sur **{a['label']}**.", f"Click **{tr(a['label'], 'en')}**.")]
    if a.get("ask"):
        steps.append(pair(f"Dans **{a['ask']}**, saisissez l'information exacte demandée, en décrivant les faits et leur référence vérifiable.", f"In **{tr(a['ask'], 'en')}**, enter the exact information requested, describing the facts and their verifiable reference."))
    if a.get("confirm") or a.get("ask"):
        steps.append(pair(f"Lisez la confirmation, puis confirmez avec **{a['label']}**.", f"Read the confirmation, then confirm with **{tr(a['label'], 'en')}**."))
    steps.append(pair("Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.", "Reopen the detail to check the new state and latest **History** entry."))
    return dict(id=task_id, title=pair(a["label"] + " : " + s["title"], tr(a["label"], "en") + ": " + tr(s["title"], "en")),
        role=pair(*ROLES[s["module"]]), frequency="occasional",
        goal=pair(f"Appliquer la décision « {a['label']} » à la bonne fiche et en contrôler la trace.", f"Apply the “{tr(a['label'], 'en')}” decision to the correct record and check its audit trace."),
        before=pair("La décision a été approuvée et votre profil autorise cette action." + (" Statut de départ autorisé : " + ", ".join(states) + "." if states else "") + (" Effet annoncé : " + (a.get("text") or a.get("confirm")) if a.get("text") or a.get("confirm") else ""), "The decision is approved and your profile permits the action." + (" Allowed starting status: " + ", ".join(tr(v, "en") for v in states) + "." if states else "") + (" Announced effect: " + narrative(a.get("text") or a.get("confirm"), "en") if a.get("text") or a.get("confirm") else "")),
        steps=steps,
        result=pair("L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.", "The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job."),
        trouble=pair("Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.", "Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry."),
        covers=[s["id"] + ":" + a["id"]])


def view_task(s, a):
    printable = a["id"] in ("print", "label", "receipt", "ledger", "manifest", "journal", "stmt", "cert", "order", "rel", "releve", "sheet", "preview")
    steps = [pair(f"Ouvrez **{path_for(s, 'fr')}**.", f"Open **{path_for(s, 'en')}**."),
             pair("Recherchez le nom ou le numéro de la fiche concernée.", "Search for the relevant record's name or number."),
             pair("Sur sa ligne, ouvrez le menu **•••**.", "Open the **•••** menu on its row."),
             pair(f"Cliquez sur **{a['label']}**.", f"Click **{tr(a['label'], 'en')}**."),
             pair("Contrôlez la référence, le nom et les dates du document avant d'utiliser ses chiffres.", "Check the document reference, name and dates before using its figures.")]
    if printable:
        steps += [pair("Cliquez sur **Imprimer** dans le document si vous devez le remettre sur papier ou en PDF.", "Click **Print** within the document when paper/PDF output is required."),
                  pair("Vérifiez le document produit et classez-le avec la référence d'origine.", "Check the produced document and file it with the original reference.")]
    return dict(id="VIEW-" + s["id"] + "-" + a["id"],
        title=pair("Consulter : " + a["label"] + " — " + s["title"], "Review: " + tr(a["label"], "en") + " — " + tr(s["title"], "en")),
        role=pair(*ROLES[s["module"]]), frequency="daily",
        goal=pair("Retrouver le document ou l'historique lié à la bonne fiche, sans ressaisir ses données.", "Find the document or history linked to the correct record without re-entering its data."),
        before=pair("Vous pouvez consulter la fiche dans son agence et ouvrir ce document. Préparez sa référence exacte.", "You can view the record in its branch and open this document. Have its exact reference ready."),
        steps=steps, result=pair("Le document ouvert correspond à la fiche choisie. Une consultation ou une impression ne modifie pas son état ni son règlement.", "The opened document matches the chosen record. Viewing or printing does not change its state or settlement."),
        trouble=pair("Si le document est vide, vérifiez la référence et les dates. Si le bouton manque, vérifiez le droit et l'état de la fiche. Pour un problème d'impression, contrôlez le PDF ou la file d'attente avant de recommencer.", "If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying."),
        covers=[s["id"] + ":" + a["id"]])


def load_tasks():
    groups = {key: [] for key in GUIDES}
    for f in (HERE / "tasks").glob("*.json"):
        groups[f.stem] = json.loads(f.read_text())
    covered = {c for tasks in groups.values() for task in tasks for c in task.get("covers", [])}
    mod_guide = {v[2]: k for k, v in GUIDES.items() if not k.startswith("01-")}
    for s in SCREENS.values():
        dest = "01-prise-en-main" if s["id"] == "perso-contacts" else mod_guide[s["module"]]
        if s.get("can_create") and s.get("fields") and s["id"] + ":create" not in covered:
            record = reference_task(s)
            if s["id"] == "perso-contacts":
                record["role"] = pair("Tout utilisateur habilité", "Any authorized user")
                record["title"] = pair("Ajouter une personne à votre carnet d’adresses", "Add a person to your address book")
                record["before"] = pair("Préparez les coordonnées autorisées. Choisissez Privée pour votre carnet personnel ; Publique partage la fiche selon les droits de l’entreprise.", "Have approved contact details ready. Choose Private for your personal book; Public shares the record under company permissions.")
            groups[dest].append(record)
        for a in s.get("transitions", []):
            if s["id"] + ":" + a["id"] not in covered:
                groups[dest].append(transition_task(s, a))
        for a in s.get("row_actions", []) + s.get("toolbar", []):
            if s["id"] + ":" + a["id"] in covered:
                continue
            if a.get("kind") == "post":
                groups[dest].append(transition_task(s, a))
            elif a["id"] in ("hist", "ledger", "manifest", "seats", "tickets", "print", "label", "receipt", "track", "journal", "stmt", "cert", "order", "schedule", "slips", "ops", "rel", "releve", "sheet", "invoices", "preview"):
                groups[dest].append(view_task(s, a))
    # Friendly task IDs keep implementation identifiers out of the printed guides.
    prefixes = {"01": "PERS", "02": "PIL", "03": "TRA", "04": "MER", "05": "TAL", "06": "EQU"}
    for guide, tasks in groups.items():
        counters = {"REF": 0, "ACT": 0, "VIEW": 0, "SET": 0}
        for t in tasks:
            kind = t["id"].split("-", 1)[0]
            if kind in counters:
                counters[kind] += 1
                if kind != "SET":
                    t["generated_from"] = t["id"]
                t["id"] = f"{prefixes[guide[:2]]}-{kind[0]}{counters[kind]:02d}"
    return groups


def field_table(screen_id, lang):
    s = FIELD_SCREENS[screen_id]
    rows = ["### " + ("Tableau de saisie" if lang == "fr" else "Entry table"), "",
            "| " + ("Champ | Saisie et contrôle |" if lang == "fr" else "Field | Entry and check |"), "|---|---|"]
    for f in s["fields"]:
        label = tr(f["label"], lang, s.get("i18n_ctx", ""))
        req = " *" if f["required"] else ""
        explanation = field_instruction(f, s, lang).replace("|", "/").replace("\n", " ")
        rows.append(f"| **{label}**{req} | {explanation} |")
    rows += ["", (r"\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées." if lang == "fr" else r"\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values."), ""]
    return "\n".join(rows)


def task_markdown(task, lang):
    labels = ("Objectif", "Avant de commencer", "Résultat", "En cas de problème") if lang == "fr" else ("Goal", "Before you start", "Result", "If something goes wrong")
    parts = [f"## {task['id']} — {task['title'][lang]}", "", f"**{'Pour' if lang == 'fr' else 'For'} :** {task['role'][lang]}", "",
             f"**{labels[0]} :** {task['goal'][lang]}", "", f"**{labels[1]} :** {task['before'][lang]}", ""]
    for i, step in enumerate(task["steps"], 1):
        text = step[lang]
        # The English command names must match the application's translator,
        # rather than a writer's independent translation of a button.
        if lang == "en":
            french = re.findall(r"\*\*(.*?)\*\*", step["fr"])
            english = re.findall(r"\*\*(.*?)\*\*", text)
            if len(french) == len(english):
                commands = iter(" › ".join(tr(p.strip(), "en") for p in label.split("›")) for label in french)
                text = re.sub(r"\*\*.*?\*\*", lambda _: "**" + next(commands) + "**", text)
        parts.append(f"{i}. {text}")
    parts.append("")
    if task.get("field_screen"):
        parts.append(field_table(task["field_screen"], lang))
    for f in task.get("fields", []):
        parts.append(f"- **{f['label']}** : {f[lang]}")
    parts += ["", f"**{labels[2]} :** {task['result'][lang]}", "", f"**{labels[3]} :** {task['trouble'][lang]}", ""]
    if task.get("illustration"):
        caption = task["illustration"][lang]
        parts += [f'<figure class="task-illustration"><h3>{task["id"]} — {"Repère visuel" if lang == "fr" else "Visual aid"}</h3><div class="annotated"><img src="img/{lang}/v2-payroll-items.png" alt="{caption}"><span class="target-box" style="left:38.5%;top:32.8%;width:3.3%;height:4.8%"></span></div><figcaption>{caption}</figcaption></figure>', ""]
    return "\n".join(parts)


def link_tasks(text, tasks, lang):
    """Link task references to the same anchors used by build.py."""
    anchors = {}
    for task in tasks:
        title = task["id"] + " — " + task["title"][lang]
        anchor = re.sub(r"[^a-z0-9]+", "-", title.lower().encode("ascii", "ignore").decode()).strip("-")
        anchors[task["id"]] = anchor
    pattern = re.compile(r"(?<![\w\[/#-])(" + "|".join(re.escape(k) for k in sorted(anchors, key=len, reverse=True)) + r")(?![\w-])")
    return "\n".join(line if line.startswith(("#", "<")) else pattern.sub(lambda m: f"[{m[0]}](#{anchors[m[0]]})", line) for line in text.splitlines()) + "\n"


def main():
    groups = load_tasks()
    matrix = []
    for guide, tasks in groups.items():
        for lang in ("fr", "en"):
            title = GUIDES[guide][0 if lang == "fr" else 1]
            intro = ("Choisissez d'abord votre travail dans le sommaire. Chaque fiche indique les prérequis, les actions à effectuer et le résultat à contrôler. Les exemples utilisent Amour Mezam et des montants en XAF. Adaptez les dates à votre période réelle. Les tâches de préparation sont en fin de guide : utilisez-les lorsqu'une référence manque." if lang == "fr" else "Choose your job in the contents first. Each task gives prerequisites, actions and an outcome to check. Examples use Amour Mezam and XAF amounts. Use dates from your actual period. Setup tasks are at the end: use them when a reference is missing.")
            text = f"---\ntitre: {title}\nsous-titre: {'Guide des tâches' if lang == 'fr' else 'Task guide'}\naccroche: {'Vos travaux quotidiens, de fin de période et occasionnels, étape par étape.' if lang == 'fr' else 'Your daily, period-end and occasional jobs, step by step.'}\nroles: {'Utilisateurs et responsables habilités' if lang == 'fr' else 'Authorized users and managers'}\nversion: 2.0\ndate: {'15 décembre 2026' if lang == 'fr' else '15 December 2026'}\ntask_pages: true\n---\n\n# {'Choisir votre travail' if lang == 'fr' else 'Choose your job'}\n\n{intro}\n\n"
            for freq, headings in FREQUENCIES.items():
                selected = [t for t in tasks if t["frequency"] == freq]
                if not selected:
                    continue
                text += f"# {headings[0 if lang == 'fr' else 1]}\n\n"
                for task in selected:
                    text += task_markdown(task, lang) + "\n"
            extra = HERE / "tasks" / (guide + f"-{lang}-help.md")
            if extra.exists():
                text += extra.read_text()
            (HERE / lang).mkdir(exist_ok=True)
            (HERE / lang / (guide + ".md")).write_text(link_tasks(text, tasks, lang))
        matrix += [dict(guide=guide, id=t["id"], title=t["title"], covers=t.get("covers", []), authored="generated_from" not in t) for t in tasks]
    (HERE.parent / "task-coverage.json").write_text(json.dumps(matrix, ensure_ascii=False, indent=2) + "\n")
    for guide, tasks in groups.items():
        print(guide, len(tasks))


if __name__ == "__main__":
    main()
