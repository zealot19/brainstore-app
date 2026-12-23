from django import forms

from apps.espace.models import Contact, Task
from apps.ui.forms import UiForm


class ContactForm(UiForm):
    ui = {"scope": {"span": 2, "kind": "seg"}, "last_name": {"span": 2, "upper": True}, "first_name": {"span": 2},
          "personal_email": {"span": 3}, "personal_phone": {"span": 3}, "company_name": {"span": 3},
          "job_title": {"span": 3}, "work_email": {"span": 3}, "work_phone": {"span": 3}}

    class Meta:
        model = Contact
        fields = ["scope", "last_name", "first_name", "personal_email", "personal_phone", "company_name", "job_title",
                  "work_email", "work_phone"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        user = getattr(getattr(self, "request", None), "user", None)
        already_public = not self.instance._state.adding and self.instance.scope == Contact.PUBLIC
        if user is not None and not user.has_priv("ADMIN.contacts.manage") and not already_public:
            self.fields["scope"].choices = [(Contact.PRIVATE, "Privée")]


class TaskForm(forms.ModelForm):
    template = forms.ModelChoiceField(label="Partir d'une tâche prédéfinie", queryset=Task.objects.none(), required=False,
                                      empty_label="Aucune")

    class Meta:
        model = Task
        fields = ["template", "title", "priority", "due_date", "due_time", "description", "is_template"]
        widgets = {"due_date": forms.DateInput(attrs={"type": "date"}), "due_time": forms.TimeInput(attrs={"type": "time"}),
                   "description": forms.Textarea(attrs={"rows": 3})}
        labels = {"is_template": "Enregistrer comme tâche prédéfinie"}

    def __init__(self, *a, user=None, **kw):
        super().__init__(*a, **kw)
        self.fields["template"].queryset = Task.objects.filter(user=user, is_template=True)
        self.fields["priority"].widget = forms.HiddenInput()
        for f in self.fields.values():
            f.error_messages["required"] = "Ce champ est requis"
        self.fields["title"].error_messages["required"] = "Le titre est requis"
        self.ui = {"template": {"span": 6}, "title": {"span": 6}, "due_date": {"span": 3}, "due_time": {"span": 3},
                   "description": {"span": 6}, "is_template": {"span": 6}}


class PreferencesForm(forms.Form):
    language = forms.ChoiceField(label="Langue favorite")
    preferred_module = forms.ChoiceField(label="Module ouvert à la connexion")
    timezone = forms.ChoiceField(label="Fuseau horaire")
