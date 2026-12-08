"""Base des formulaires d'écran : reçoit la requête (société, utilisateur) et porte
les indications d'affichage `ui` (largeur de colonne, type de widget, unité, aide)."""
import re

from django import forms
from django.core.validators import MinValueValidator

YES_NO = [("1", "Oui"), ("0", "Non")]


# Champs pouvant légitimement être négatifs (soldes d'ouverture, découvert autorisé)
SIGNED_FIELDS = {"opening_balance", "min_balance"}


class NonNegative:
    """Refuse par défaut les nombres négatifs : quantités, montants, taux, jours… ne le sont jamais.
    Un formulaire liste ses exceptions dans `allow_negative`."""
    allow_negative = ()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, f in self.fields.items():
            if (isinstance(f, (forms.IntegerField, forms.DecimalField, forms.FloatField)) and f.min_value is None
                    and name not in SIGNED_FIELDS and name not in self.allow_negative):
                f.min_value = 0
                f.validators.append(MinValueValidator(0, message="Valeur négative non autorisée"))
                f.widget.attrs.setdefault("min", "0")


class UiForm(NonNegative, forms.ModelForm):
    ui = {}

    def __init__(self, *args, request=None, **kwargs):
        self.request = request
        super().__init__(*args, **kwargs)
        for name, f in self.fields.items():
            f.error_messages["required"] = "Ce champ est requis"
            if isinstance(f, forms.ModelChoiceField) and not isinstance(f, forms.ModelMultipleChoiceField):
                f.empty_label = self.ui.get(name, {}).get("empty", "—")
            if isinstance(f, forms.TypedChoiceField) or isinstance(f, forms.ChoiceField):
                pass

    @property
    def company(self):
        return getattr(self.request, "company", None)

    def clean(self):
        """Contrôles communs : tout champ téléphone (`…phone`) doit être un numéro plausible."""
        data = super().clean()
        for name, v in list(data.items()):
            if (name == "phone" or name.endswith("_phone")) and isinstance(v, str) and v.strip() and not phone_ok(v):
                self.add_error(name, "Numéro de téléphone invalide (8 à 15 chiffres, indicatif + facultatif)")
        return data


_PHONE = re.compile(r"^\+?\d{8,15}$")


def phone_ok(v):
    """+237 6 90 00 00 01, 690000001, 00237-690… : 8 à 15 chiffres une fois espaces, points et tirets retirés."""
    return bool(_PHONE.match(re.sub(r"[\s.\-/()]", "", v)))


def seg(choices):
    """Champ « segmenté » (Oui/Non, Actif/Inactif…)."""
    return forms.ChoiceField(choices=choices)
