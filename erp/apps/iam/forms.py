from django import forms

from apps.core.models import Branch
from apps.iam.models import Profile, User
from apps.ui.forms import UiForm


class ProfileForm(UiForm):
    ui = {"name": {"span": 4, "upper": True}, "status": {"span": 2, "kind": "seg"}, "description": {"span": 6}}

    class Meta:
        model = Profile
        fields = ["name", "status", "description"]
        widgets = {"description": forms.Textarea(attrs={"rows": 3})}


class UserForm(UiForm):
    new_password = forms.CharField(label="Mot de passe", required=False, widget=forms.PasswordInput,
                               help_text="Vide = lien d'activation envoyé.")
    ui = {"title": {"span": 2, "kind": "seg"}, "last_name": {"span": 2, "upper": True}, "first_name": {"span": 2},
          "employee_no": {"span": 2, "help": "Auto si vide (USE000)."}, "job_title": {"span": 4},
          "birth_date": {"span": 3}, "birth_place": {"span": 3},
          "work_email": {"span": 3}, "work_phone": {"span": 3}, "personal_email": {"span": 3},
          "personal_phone": {"span": 3}, "address": {"span": 6},
          "is_superuser": {"span": 2, "help": "Tous les droits, sans profil."}, "username": {"span": 2},
          "new_password": {"span": 2}, "profiles": {"span": 6}, "default_branch": {"span": 3}, "branches": {"span": 6}}

    class Meta:
        model = User
        fields = ["title", "last_name", "first_name", "employee_no", "job_title", "birth_date", "birth_place",
                  "work_email", "work_phone", "personal_email", "personal_phone", "address",
                  "is_superuser", "username", "profiles", "default_branch", "branches"]
        widgets = {"address": forms.Textarea(attrs={"rows": 3}), "birth_date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        self.fields["profiles"].queryset = Profile.objects.filter(company=c, status=Profile.ACTIVE)
        self.fields["branches"].queryset = Branch.objects.filter(company=c)
        self.fields["default_branch"].queryset = Branch.objects.filter(company=c, status=Branch.ACTIVE)
        self.fields["default_branch"].required = True
        self.fields["profiles"].required = False
        self.fields["branches"].required = False
        self.fields["username"].help_text = ""
        if not self.instance._state.adding:  # UUID pk is set even before the first save
            self.fields["new_password"].help_text = "Laissé vide = inchangé."
        self.order_fields(["title", "last_name", "first_name", "employee_no", "job_title", "birth_date", "birth_place",
                           "work_email", "work_phone", "personal_email", "personal_phone", "address", "is_superuser",
                           "username", "new_password", "profiles", "default_branch", "branches"])
        if self.request is not None and not self.request.user.is_superuser:
            self.fields["is_superuser"].disabled = True
            self.fields["is_superuser"].help_text = "Réservé aux super administrateurs."

        from apps.tenancy.context import current_scope
        scope = current_scope()
        if scope is not None and scope.mode == "tenant":
            self.fields["is_superuser"].label = "Administrateur de l'entreprise"
            self.fields["is_superuser"].disabled = True
            self.fields["is_superuser"].help_text = "Utilisez le transfert d'administration pour changer le titulaire."

    def clean_username(self):
        return (self.cleaned_data["username"] or "").strip().lower()


