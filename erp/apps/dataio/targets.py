"""Tables importables de cette installation (déclarées dans les manifestes) et
leur correspondance vers les modèles Django.

Les tables des modules non encore construits (sal_personnels, bus_vehicules…)
restent décrites par leur routine : l'en-tête et l'aperçu sont contrôlés, mais
l'exécution est refusée tant que le module n'est pas installé dans ce dépôt.
"""
from dataclasses import dataclass, field


@dataclass
class Target:
    table: str
    model_label: str
    fields: list
    natural_key: str
    required: list = field(default_factory=list)
    choices_map: dict = field(default_factory=dict)


TARGETS = {
    "core_branch": Target("core_branch", "core.Branch", ["code", "name", "country_code", "city", "phone", "email", "address"],
                          "code", ["code", "name", "city"]),
    "core_currency": Target("core_currency", "core.Currency", ["code", "name", "symbol"], "code", ["code", "name"]),
    "ws_contact": Target("ws_contact", "espace.Contact",
                         ["scope", "last_name", "first_name", "personal_email", "personal_phone", "company_name",
                          "job_title", "work_email", "work_phone"], "", ["last_name"],
                         {"scope": {"PUBLIQUE": "PUBLIC", "PRIVEE": "PRIVATE", "PRIVÉE": "PRIVATE"}}),
    "std_routines": Target("std_routines", "dataio.ImportRoutine", ["module_code", "label", "main_table", "headers"],
                           "label", ["module_code", "label", "main_table", "headers"]),
}
ALIASES = {"std_routines": {"module": "module_code", "libelle": "label", "table": "main_table", "entetes": "headers"}}


def get(table):
    return TARGETS.get(table)


def table_label(table):
    """« core_branch » → « Agences » (nom du modèle cible), le code de table restant l'identifiant technique."""
    t = TARGETS.get(table)
    if t is None:
        return table
    from django.apps import apps as django_apps
    try:
        return str(django_apps.get_model(t.model_label)._meta.verbose_name_plural).capitalize()
    except LookupError:
        return table


def resolve_field(target, field_name):
    return ALIASES.get(target.table, {}).get(field_name, field_name)
