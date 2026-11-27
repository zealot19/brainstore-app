"""Base des formulaires d'écran : reçoit la requête (société, utilisateur) et porte
les indications d'affichage `ui` (largeur de colonne, type de widget, unité, aide)."""
from django import forms

YES_NO = [("1", "Oui"), ("0", "Non")]


class UiForm(forms.ModelForm):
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


def seg(choices):
    """Champ « segmenté » (Oui/Non, Actif/Inactif…)."""
    return forms.ChoiceField(choices=choices)
