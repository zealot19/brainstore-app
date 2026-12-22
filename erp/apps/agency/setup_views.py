"""Loopback-only first-use interface; no customer or vendor secrets in responses."""
import ipaddress
from django import forms
from django.conf import settings
from django.http import HttpResponseForbidden
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_http_methods
from .enrollment import enroll, EnrollmentError
from .runtime_setup import load_instance


class SetupForm(forms.Form):
    licence_code = forms.CharField(label='Code de licence du logiciel', max_length=2048,
                                  widget=forms.PasswordInput(attrs={'autocomplete': 'off'}))
    sync_token = forms.CharField(label='Jeton de synchronisation', max_length=256,
                                widget=forms.PasswordInput(attrs={'autocomplete': 'off', 'placeholder': 'BS1.societe.…'}))


@sensitive_post_parameters('licence_code', 'sync_token')
@csrf_protect
@require_http_methods(['GET', 'POST'])
def setup(request):
    try:
        local = ipaddress.ip_address(request.META.get('REMOTE_ADDR', '')).is_loopback
    except ValueError:
        local = False
    if not local: return HttpResponseForbidden('Ouvrez la configuration sur le serveur de cette agence.')
    instance = load_instance(settings.AGENCY_DATA_DIR)
    form = SetupForm(request.POST if request.method == 'POST' else None)
    message = ''
    ready = instance['state'] == 'READY'
    configured = instance.get('uplink_base_url') or ''
    if request.method == 'POST' and configured and not ready and form.is_valid():
        try:
            enroll(settings.AGENCY_DATA_DIR, form.cleaned_data['sync_token'], form.cleaned_data['licence_code'])
            ready = True
        except EnrollmentError as error:
            message = str(error)
        except Exception:
            # Parser/database/network exceptions can contain credentials. Keep the
            # operator response bounded, and retain the resumable private state.
            message = 'La configuration n’a pas abouti. Réessayez pour reprendre ; contactez votre administrateur si nécessaire.'
        # Never reflect submitted credentials into the returned page.
        form = SetupForm()
    return render(request, 'agency/setup.html', {'form': form, 'message': message,
                    'ready': ready, 'uplink_base_url': configured})


def home(request):
    return redirect('/setup/')
