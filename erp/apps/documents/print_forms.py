import re
from decimal import Decimal
from django import forms
from apps.documents.models import PrintSettings
from apps.documents.printing import PRINT_DOCUMENTS


class PrintSettingsForm(forms.ModelForm):
    trip_signatures = forms.CharField(label='Signatures voyages (une par ligne)', required=False, widget=forms.Textarea)
    courier_signatures = forms.CharField(label='Signatures colis / bagages (une par ligne)', required=False, widget=forms.Textarea)

    class Meta:
        model = PrintSettings
        exclude = ('company','updated_at')
        widgets = {name:forms.Textarea(attrs={'rows':3}) for name in
                   ('terms','front_note','footer_text','parcel_terms','baggage_note','address','agencies','paper_sizes')}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class':'sw' if isinstance(field.widget,forms.CheckboxInput) else 'in'})
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs['rows'] = 3
            if isinstance(field.widget, forms.ClearableFileInput):
                field.widget.attrs['class'] = 'in file-input'
            if name.endswith('_color'):
                field.widget = forms.TextInput(attrs={'class':'in','type':'color'})
        for name in ('trip_signatures','courier_signatures'):
            if not self.is_bound:
                self.initial[name] = '\n'.join(getattr(self.instance, name) or [])

    @property
    def sections(self):
        groups = [
            ('Identité sur les documents', ['display_name', 'slogan', 'phone', 'email', 'address', 'niu', 'rccm']),
            ('Images et couleurs', ['logo', 'watermark', 'ink_color', 'accent_color', 'band_color', 'show_watermark']),
            ('Billet voyageur', ['ticket_width_mm', 'ticket_height_mm', 'ticket_reverse', 'detachable_stub', 'show_qr', 'front_note', 'terms']),
            ('Reçus et signatures', ['parcel_terms', 'baggage_note', 'trip_signatures', 'courier_signatures']),
            ('Pied de page', ['footer_text', 'show_generated_at', 'show_page_numbers']),
        ]
        return [(title, [self[name] for name in names]) for title, names in groups]

    def clean(self):
        data = super().clean()
        for name in ('ink_color','accent_color','band_color'):
            if data.get(name) and not re.fullmatch(r'#[0-9a-fA-F]{6}', data[name]):
                self.add_error(name, 'Couleur hexadécimale requise (#112233).')
        for name in ('ticket_width_mm','ticket_height_mm'):
            value = data.get(name)
            if value is not None and (not value.is_finite() or value < (1 if name=='ticket_width_mm' else 0) or value > 1000):
                self.add_error(name, 'Dimension entre 1 et 1000 mm ; hauteur 0 pour un rouleau.')
        for name in ('trip_signatures','courier_signatures'):
            data[name] = [line.strip() for line in data.get(name,'').splitlines() if line.strip()][:12]
        sizes = data.get('paper_sizes') or {}
        try:
            if not isinstance(sizes, dict) or set(sizes) - PRINT_DOCUMENTS.keys():
                raise ValueError
            for dimensions in sizes.values():
                if not isinstance(dimensions,dict) or set(dimensions) != {'width','height'}:
                    raise ValueError
                width, height = Decimal(str(dimensions['width'])), Decimal(str(dimensions['height']))
                if not width.is_finite() or not height.is_finite() or not 1<=width<=1000 or not 0<=height<=1000:
                    raise ValueError
                dimensions.update(width=float(width), height=float(height))
            data['paper_sizes'] = sizes
        except (ValueError, TypeError, ArithmeticError):
            self.add_error('paper_sizes','Formats invalides : largeur 1–1000 mm, hauteur 0–1000 mm.')
        agencies = data.get('agencies') or []
        if not isinstance(agencies,list) or any(not isinstance(row,dict) or set(row)-{'name','address','phone'} or
                any(not isinstance(v,str) or len(v)>250 for v in row.values()) for row in agencies):
            self.add_error('agencies','Liste d’agences attendue (name, address, phone).')
        return data
