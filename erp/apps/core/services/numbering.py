"""Numérotation : core.next_number(key) — matricules, numéros de documents."""
from apps.tenancy import db as transaction

from apps.core.models import NumberSequence

DEFAULTS = {"USER": ("USE", 3)}


@transaction.atomic
def next_number(company, key, prefix=None, padding=None, exists=None):
    """Renvoie le prochain numéro (ex. USE015). `exists(code)` permet de sauter un
    numéro déjà pris (saisie manuelle antérieure)."""
    dp, dpad = DEFAULTS.get(key, ("", 4))
    seq, _ = NumberSequence.objects.select_for_update().get_or_create(
        company=company, key=key,
        defaults={"prefix": prefix if prefix is not None else dp, "padding": padding or dpad})
    while True:
        code = f"{seq.prefix}{str(seq.next_value).zfill(seq.padding)}"
        seq.next_value += 1
        if not exists or not exists(code):
            break
    seq.save(update_fields=["next_value", "updated_at"])
    return code
