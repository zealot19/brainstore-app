"""Carte de propriété : sens de synchro de chaque modèle.

DOWN = configuration détenue par le master, en lecture seule sur les agences.
UP   = données créées sur les sites (relayées par le master vers les autres).
Tout modèle synchronisable non listé ici est échangé dans les deux sens sans
garde de lecture seule.
"""
from apps.sync import registry

_DOWN = [
    "core.Company", "core.CompanySettings", "core.Branch", "core.Currency", "core.ExchangeRate",
    "iam.ModuleCatalog", "iam.FunctionCatalog", "iam.PrivilegeCatalog",
    "iam.Profile", "iam.ProfileModule", "iam.ProfileFunction", "iam.ProfilePrivilege", "iam.User",
    "plateforme.InstalledModule",
    "documents.DocumentTemplate", "documents.DocumentTemplateVersion",
    "dataio.ImportRoutine", "dataio.ImportRoutineField",
    "messagerie.MailServer", "messagerie.MailAccount",
    "audit.AuditTrigger", "hr.RuleSchedule",
]

_UP = [
    "core.Attachment",
    "espace.Contact", "espace.Task", "espace.UserPreference",
    "messagerie.InternalMessage", "messagerie.InternalRecipient",
]


def register_all():
    for label in _DOWN:
        registry.register(label, registry.DOWN)
    for label in _UP:
        registry.register(label, registry.UP)
