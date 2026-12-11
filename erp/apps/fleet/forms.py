"""Scoped helpers shared by fleet editors."""
from django import forms
from django.db.models import Q
from apps.ui.forms import UiForm


class FleetForm(UiForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.instance.company = self.company
        for name, field in self.fields.items():
            if isinstance(field, (forms.ModelChoiceField, forms.ModelMultipleChoiceField)):
                if any(f.name == 'company' for f in field.queryset.model._meta.fields):
                    field.queryset = field.queryset.filter(company=self.company)
                    if any(f.name == 'active' for f in field.queryset.model._meta.fields):
                        current = []
                        if not self.instance._state.adding:
                            if isinstance(field, forms.ModelMultipleChoiceField):
                                current = list(getattr(self.instance, name).values_list('pk', flat=True))
                            else:
                                current = [getattr(self.instance, name + '_id', None)]
                        field.queryset = field.queryset.filter(Q(active=True) | Q(pk__in=current))
            if isinstance(field, forms.DateField):
                field.widget = forms.DateInput(attrs={'type': 'date'})
            self.ui.setdefault(name, {'span': 3})

    def clean(self):
        data = super().clean()
        if 'code' in data:
            data['code'] = data['code'].strip().upper()
            if data['code'] and self._meta.model.objects.filter(company=self.company, code=data['code']).exclude(pk=self.instance.pk).exists():
                self.add_error('code', 'Ce code existe déjà.')
        return data
