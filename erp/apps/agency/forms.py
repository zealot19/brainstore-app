from django import forms
from django.core.exceptions import ValidationError
from apps.iam import mfa


class ApprovalForm(forms.Form):
    password=forms.CharField(label="Votre mot de passe",widget=forms.PasswordInput(attrs={"autocomplete":"current-password","class":"in"}))
    def __init__(self,*args,request,**kwargs):
        self.request=request
        super().__init__(*args,**kwargs)
    def clean_password(self):
        value=self.cleaned_data["password"]
        if not self.request.user.check_password(value):raise ValidationError("Confirmez votre mot de passe actuel.")
        if mfa.requires_mfa(self.request.user) and not mfa.assured(self.request):raise ValidationError("Terminez la vérification MFA avant cette approbation.")
        return value


class PairingForm(ApprovalForm):
    branch=forms.ModelChoiceField(label="Agence",queryset=None,widget=forms.Select(attrs={"class":"in"}))
    expires_minutes=forms.IntegerField(label="Validité du code (minutes)",min_value=1,max_value=60,initial=15,widget=forms.NumberInput(attrs={"class":"in"}))
    offline_hours=forms.IntegerField(label="Autorisation hors ligne (heures)",min_value=1,max_value=168,initial=72,widget=forms.NumberInput(attrs={"class":"in"}),help_text="Une révocation en ligne ne peut être reçue par un serveur déconnecté. L’accès local devra expirer à cette limite après sa dernière autorisation.")
    def __init__(self,*args,branches,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields["branch"].queryset=branches


class InstallationActionForm(ApprovalForm):
    reason=forms.CharField(label="Motif",max_length=500,widget=forms.Textarea(attrs={"class":"in","rows":2}))
