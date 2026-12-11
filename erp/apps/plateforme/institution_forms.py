"""Explicit allowlists: tenant editors can never assign deployment authority."""
from django import forms
from django.core.exceptions import ValidationError

from apps.core.models import Company, CompanySettings
from apps.iam.models import User, USERNAME_RE
from apps.plateforme.models import CommercialPackage


class ConsoleForm(forms.ModelForm):
    """Present existing console fields using the application's shared form controls."""
    field_groups = ()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'sw' if isinstance(field.widget, forms.CheckboxInput) else 'in'

    @property
    def sections(self):
        return [(title, [self[name] for name in names if name in self.fields])
                for title, names in self.field_groups if any(name in self.fields for name in names)]


class CommercialPackageForm(ConsoleForm):
    field_groups = [
        ('Identification de l’offre', ['code', 'name', 'currency_code']),
        ('Tarifs', ['price_monthly', 'price_yearly']),
        ('Conditions du contrat', ['max_users', 'max_agencies', 'has_api_access', 'is_active']),
    ]
    class Meta:
        model = CommercialPackage
        fields = ["code", "name", "currency_code", "price_monthly", "price_yearly", "max_users", "max_agencies",
                  "has_api_access", "is_active"]

    def clean_currency_code(self):
        code = self.cleaned_data["currency_code"].upper()
        if len(code) != 3 or not code.isascii() or not code.isalpha():
            raise ValidationError("Code ISO de devise sur trois lettres requis.")
        return code

    def clean_code(self):
        return self.cleaned_data["code"].upper()


class InstitutionForm(ConsoleForm):
    field_groups = [
        ('Identité de l’institution', ['name', 'legal_name', 'slogan', 'legal_form', 'code']),
        ('Informations légales', ['cnps_number', 'vat_number', 'postal_code']),
        ('Coordonnées', ['phone', 'email', 'address', 'city', 'country_code']),
        ('Offre et disponibilité', ['package', 'is_active']),
        ('Administrateur initial', ['admin_username', 'admin_email', 'admin_last_name', 'admin_password']),
    ]
    code = forms.CharField(label="Code société", max_length=20)
    is_active = forms.BooleanField(label="Société active", required=False)
    package = forms.ModelChoiceField(label="Offre commerciale", queryset=CommercialPackage.objects.all(), required=False)
    admin_username = forms.RegexField(USERNAME_RE, label="Identifiant administrateur initial", max_length=30)
    admin_email = forms.EmailField(label="E-mail administrateur initial", max_length=120)
    admin_last_name = forms.CharField(label="Nom administrateur initial", max_length=60)
    admin_password = forms.CharField(label="Mot de passe initial", min_length=8, widget=forms.PasswordInput,
                                    help_text="Changement imposé à la première connexion ; aucun e-mail envoyé.")

    class Meta:
        model = CompanySettings
        fields = ["name", "legal_name", "slogan", "legal_form", "cnps_number", "vat_number", "postal_code",
                  "phone", "email", "address", "city", "country_code"]

    def __init__(self, *args, company=None, **kwargs):
        self.company = company
        if company:
            kwargs["instance"] = company.settings
        super().__init__(*args, **kwargs)
        if company:
            self.initial.update(code=company.code, is_active=company.is_active,
                                package=getattr(getattr(company, "commercial_profile", None), "package_id", None))
            self.fields["code"].disabled = True
            for field in ("admin_username", "admin_email", "admin_last_name", "admin_password"):
                self.fields.pop(field)
        else:
            self.initial["is_active"] = True

    def clean_code(self):
        code = self.cleaned_data["code"].upper()
        if Company.objects.filter(code__iexact=code).exclude(pk=getattr(self.company, "pk", None)).exists():
            raise ValidationError("Ce code de société existe déjà.")
        return code

    def clean_admin_username(self):
        username = self.cleaned_data["admin_username"].lower()
        if User.all_objects.filter(username__iexact=username).exists():
            raise ValidationError("Cet identifiant existe déjà.")
        return username

    def clean_admin_email(self):
        email = self.cleaned_data["admin_email"]
        if User.all_objects.filter(work_email__iexact=email).exists():
            raise ValidationError("Cet e-mail existe déjà.")
        return email
