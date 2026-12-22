"""Public onboarding values; connection credentials never come from this form."""
import re

from django import forms
from django.utils.text import slugify

from apps.plateforme import manifests

RESERVED_SLUGS = frozenset({"platform", "static", "media", "api", "ui", "connexion", "deconnexion", "health", "favicon", "admin"})


class CompanyProvisionForm(forms.Form):
    name = forms.CharField(label="Nom de l'entreprise", max_length=120)
    code = forms.CharField(label="Code de l'entreprise", max_length=20)
    slug = forms.CharField(label="Identifiant dans l’adresse web de l’entreprise", help_text="Exemple : amour-mezam pour /amour-mezam/.", max_length=80, required=False)
    country = forms.ChoiceField(label="Configuration du pays", choices=[("CM", "Cameroun")], initial="CM")
    language = forms.ChoiceField(label="Langue initiale", choices=[("fr-FR", "Français"), ("en-GB", "English")], initial="fr-FR")
    city = forms.CharField(label="Ville du siège", max_length=60)
    admin_username = forms.RegexField(label="Identifiant de l'administrateur", regex=r"^[a-z0-9._-]{3,30}$")
    admin_email = forms.EmailField(label="E-mail de l'administrateur", max_length=120)
    admin_last_name = forms.CharField(label="Nom de l'administrateur", max_length=80)
    modules = forms.MultipleChoiceField(label="Modules demandés", choices=[], initial=["ADMIN"])

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["modules"].choices = [(code, manifest["name"]) for code, manifest in manifests.all_manifests().items()]

    def clean_code(self):
        value = self.cleaned_data["code"].strip().upper()
        if not re.fullmatch(r"[A-Z0-9][A-Z0-9_-]{0,19}", value) or value in {"CONTROL", "PLATFORM"}:
            raise forms.ValidationError("Code d'entreprise invalide ou réservé")
        return value

    def clean_slug(self):
        value = self.cleaned_data.get("slug", "").strip().lower() or slugify(self.cleaned_data.get("name", ""))
        if value in RESERVED_SLUGS or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value) or len(value) > 80:
            raise forms.ValidationError("Adresse d'entreprise invalide ou réservée")
        return value

    def clean_admin_email(self):
        return self.cleaned_data["admin_email"].lower()

    def clean_modules(self):
        return sorted(set(self.cleaned_data["modules"]) | {"ADMIN"})


class OwnerActivationForm(forms.Form):
    activation_token = forms.CharField(max_length=128, widget=forms.HiddenInput)
    password = forms.CharField(label="Nouveau mot de passe", min_length=8, max_length=256,
                               widget=forms.PasswordInput(attrs={"autocomplete": "new-password", "class": "in"}))
    confirm = forms.CharField(label="Confirmer le mot de passe", max_length=256,
                              widget=forms.PasswordInput(attrs={"autocomplete": "new-password", "class": "in"}))

    def clean(self):
        data = super().clean()
        if data.get("password") != data.get("confirm"):
            self.add_error("confirm", "Les mots de passe doivent être identiques")
        return data


class OwnerTransferForm(forms.Form):
    replacement = forms.ModelChoiceField(label="Nouvel administrateur", queryset=None)
    current_password = forms.CharField(label="Votre mot de passe actuel", widget=forms.PasswordInput(attrs={"class": "in", "autocomplete": "current-password"}))
    reason = forms.CharField(label="Motif du transfert", max_length=500, widget=forms.Textarea(attrs={"class": "in", "rows": 2}))

    def __init__(self, *args, actor, **kwargs):
        super().__init__(*args, **kwargs)
        self.actor = actor
        from apps.iam.models import User
        self.fields["replacement"].queryset = User.objects.filter(company_id=actor.company_id, status=User.ACTIVE).exclude(pk=actor.pk).exclude(password__startswith="!")
        self.fields["replacement"].widget.attrs["class"] = "in"

    def clean_current_password(self):
        value = self.cleaned_data["current_password"]
        if not self.actor.check_password(value):
            raise forms.ValidationError("Mot de passe incorrect.")
        return value


class SupportIssueForm(forms.Form):
    reason = forms.CharField(label="Motif de l'assistance", max_length=500,
                             widget=forms.Textarea(attrs={"rows": 2, "class": "in"}))
    expires_minutes = forms.IntegerField(label="Durée (minutes)", min_value=1, max_value=60, initial=30,
                                        widget=forms.NumberInput(attrs={"class": "in"}))


class SupportEntryForm(forms.Form):
    support_token = forms.CharField(widget=forms.HiddenInput(attrs={"id": "id_support_token"}), max_length=100)
