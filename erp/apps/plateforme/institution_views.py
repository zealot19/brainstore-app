from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from apps.tenancy import db as transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from apps.audit.services import emit
from apps.core.models import Company
from apps.plateforme.institution_forms import CommercialPackageForm, InstitutionForm
from apps.plateforme.models import CommercialPackage
from apps.plateforme.services.institutions import require_operator, save_institution


@require_http_methods(["GET"])
def institutions(request):
    require_operator(request.user)
    rows = Company.objects.select_related("settings", "commercial_profile__package").order_by("code")
    return render(request, "plateforme/institutions.html", {"institutions": rows})


@require_http_methods(["GET", "POST"])
def institution_edit(request, pk=None):
    require_operator(request.user)
    company = get_object_or_404(Company, pk=pk) if pk else None
    form = InstitutionForm(request.POST or None, company=company)
    if request.method == "POST" and form.is_valid():
        try:
            save_institution(form, request.user)
        except ValidationError as exc:
            form.add_error(None, exc)
        except IntegrityError:
            form.add_error(None, "Un code, identifiant ou e-mail existe déjà. Vérifiez les données.")
        else:
            messages.success(request, "Institution enregistrée.")
            return redirect("plateforme:institutions")
    return render(request, "plateforme/institution_form.html", {"form": form, "company": company})


@require_http_methods(["GET"])
def packages(request):
    require_operator(request.user)
    return render(request, "plateforme/packages.html", {"packages": CommercialPackage.objects.all()})


@require_http_methods(["GET", "POST"])
def package_edit(request, pk=None):
    require_operator(request.user)
    package = get_object_or_404(CommercialPackage, pk=pk) if pk else None
    form = CommercialPackageForm(request.POST or None, instance=package)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            package = form.save()
            emit("ADMIN", "offres", "edit" if pk else "create", obj=package, user=request.user,
                 company=request.company, label=f"Offre commerciale enregistrée : {package.code}")
        messages.success(request, "Offre commerciale enregistrée.")
        return redirect("plateforme:packages")
    return render(request, "plateforme/package_form.html", {"form": form, "package": package})
