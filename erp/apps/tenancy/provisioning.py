"""Separate company provisioning metadata from long-running infrastructure work."""
import uuid

from django.core.exceptions import ValidationError
from django.db import IntegrityError

from apps.tenancy import db as transaction

from .authorization import require_general_admin
from .forms import CompanyProvisionForm
from .models import ProvisioningJob, Tenant


def provision_company(actor, data, request_key):
    require_general_admin(actor)
    form = CompanyProvisionForm(data)
    if not form.is_valid():
        raise ValidationError(form.errors.as_data())
    try:
        key = uuid.UUID(str(request_key))
    except (ValueError, TypeError, AttributeError):
        raise ValidationError("Identifiant de requête invalide")
    payload = dict(form.cleaned_data)
    with transaction.atomic():
        previous = ProvisioningJob.objects.select_for_update().filter(request_key=key).first()
        if previous:
            if previous.actor_id != actor.pk or previous.payload != payload:
                raise ValidationError("Cette requête a déjà été utilisée pour une autre création")
            return previous
        if Tenant.objects.filter(slug=payload["slug"]).exists():
            raise ValidationError({"slug": "Cette adresse d'entreprise existe déjà"})
        if Tenant.objects.filter(company_code=payload["code"]).exists():
            raise ValidationError({"code": "Ce code d'entreprise existe déjà"})
        identifier = uuid.uuid4()
        try:
            with transaction.atomic():
                tenant = Tenant.objects.create(
                    id=identifier, slug=payload["slug"], name=payload["name"], company_code=payload["code"],
                    database_alias=f"tenant_{identifier.hex}", company_id=uuid.uuid4(), owner_id=uuid.uuid4(),
                    requested_modules=payload["modules"], country_code=payload["country"],
                )
                job = ProvisioningJob.objects.create(tenant=tenant, request_key=key, actor_id=actor.pk, payload=payload)
        except IntegrityError:
            # Another request may have won the unique key/address race.
            previous = ProvisioningJob.objects.filter(request_key=key, actor_id=actor.pk, payload=payload).first()
            if previous:
                return previous
            raise ValidationError("Cette adresse ou ce code d'entreprise existe déjà")
        from apps.audit.services import emit
        emit("ADMIN", "institutions", "queue", company=actor.company, user=actor,
             params={"tenant_id": str(tenant.pk), "job_id": str(job.pk)},
             label="Création de l'entreprise mise en attente")
        return job


# Kept at module level so interruption/retry can be exercised around the real
# schema operation rather than a fake database implementation.
from .infrastructure import ensure_company_database, migrate_company_schema


def _checkpoint(job_id, lease, phase, **extra):
    from django.utils import timezone
    from datetime import timedelta
    with transaction.atomic():
        job = ProvisioningJob.objects.select_for_update().get(pk=job_id)
        if job.lease_token != lease or job.status != "RUNNING":
            raise RuntimeError("Provisioning worker lease lost")
        if phase not in job.completed_phases:
            job.completed_phases.append(phase)
        job.phase = phase
        job.lease_expires_at = timezone.now() + timedelta(minutes=20)
        for name, value in extra.items():
            setattr(job, name, value)
        job.save()
        return job


def run_provisioning(job):
    from datetime import timedelta
    from django.utils import timezone
    from django.core.exceptions import PermissionDenied
    from apps.iam.models import User
    from apps.core.models import Company, CompanyOwnership, CompanySettings
    from .context import TenantScope, current_scope, tenant_scope
    from .company_seed import seed_company
    scope = current_scope()
    if scope is None or scope.mode != "control":
        raise PermissionDenied("Provisioning runs only in the control worker")
    job_id = getattr(job, "pk", job)
    lease = uuid.uuid4()
    with transaction.atomic():
        job = ProvisioningJob.objects.select_for_update().select_related("tenant").get(pk=job_id)
        if job.status == "READY":
            return job
        if job.status == "RUNNING" and job.lease_expires_at and job.lease_expires_at > timezone.now():
            return job
        try:
            actor = User.objects.get(pk=job.actor_id)
            require_general_admin(actor)
        except (User.DoesNotExist, PermissionDenied):
            job.status, job.phase = "FAILED", "AUTH"
            job.last_error = "AUTH: PermissionDenied"
            job.lease_token = job.lease_expires_at = None
            job.save()
            Tenant.objects.filter(pk=job.tenant_id).update(status=Tenant.Status.FAILED)
            return job
        if job.tenant.owner_id is None:
            job.tenant.owner_id = uuid.uuid4()
            job.tenant.save(update_fields=["owner_id"])
        # Conditional acquisition also fences competing SQLite workers, where
        # select_for_update itself has no effect.
        acquired = ProvisioningJob.objects.filter(pk=job.pk, lease_token=job.lease_token, status=job.status).update(
            status="RUNNING", lease_token=lease, lease_expires_at=timezone.now() + timedelta(minutes=20),
            attempts=job.attempts + 1, last_error="",
        )
        if not acquired:
            return ProvisioningJob.objects.get(pk=job.pk)
        Tenant.objects.filter(pk=job.tenant_id).update(status=Tenant.Status.PROVISIONING)
    phase = "DATABASE"
    try:
        record = ensure_company_database(job.tenant)
        _checkpoint(job.pk, lease, phase)
        phase = "SCHEMA"
        migrate_company_schema(job.tenant, record)
        _checkpoint(job.pk, lease, phase)
        phase = "DATA"
        country_version = seed_company(job.tenant, job.payload, job.pk)
        _checkpoint(job.pk, lease, phase)
        phase = "VERIFY"
        with tenant_scope(TenantScope(job.tenant.pk, job.tenant.slug, job.tenant.database_alias)):
            if (list(Company.objects.values_list("pk", flat=True)) != [job.tenant.company_id]
                    or CompanyOwnership.objects.get().owner_id != job.tenant.owner_id
                    or CompanySettings.objects.get().country_profile_version != country_version):
                raise ValidationError("Company readiness validation failed")
        with transaction.atomic():
            current = ProvisioningJob.objects.select_for_update().get(pk=job.pk)
            if current.lease_token != lease or current.status != "RUNNING":
                raise RuntimeError("Provisioning worker lease lost")
            require_general_admin(User.objects.get(pk=current.actor_id))
            Tenant.objects.filter(pk=job.tenant_id).update(status=Tenant.Status.READY, country_version=country_version)
            current.status, current.phase = "READY", "READY"
            current.completed_phases = ["DATABASE", "SCHEMA", "DATA", "VERIFY"]
            current.lease_token = current.lease_expires_at = None
            current.save()
            return current
    except Exception as error:
        # Persist an actionable phase/type; never persist connection strings,
        # SQL text, generated passwords or arbitrary exception contents.
        with transaction.atomic():
            changed = ProvisioningJob.objects.filter(pk=job.pk, lease_token=lease).update(
                status="FAILED", phase=phase, last_error=f"{phase}: {type(error).__name__}",
                lease_token=None, lease_expires_at=None,
            )
            if changed:
                Tenant.objects.filter(pk=job.tenant_id).update(status=Tenant.Status.FAILED)
        return ProvisioningJob.objects.get(pk=job.pk)
