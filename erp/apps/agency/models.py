"""Cloud approvals and device metadata; raw enrollment secrets are never stored."""
import uuid
from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


class AgencyInstallation(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    company=models.ForeignKey("core.Company",on_delete=models.PROTECT)
    branch=models.ForeignKey("core.Branch",on_delete=models.PROTECT)
    peer=models.OneToOneField("sync.SyncPeer",on_delete=models.PROTECT,related_name="installation")
    reference_namespace=models.CharField(max_length=10,blank=True,default="",editable=False,validators=[RegexValidator(r"^[A-Z0-9]{1,10}$")])
    label=models.CharField(max_length=100)
    app_version=models.CharField(max_length=40)
    schema_version=models.CharField(max_length=64)
    state=models.CharField(max_length=20,default="ENROLLED")
    branch_licensing = models.BooleanField(default=False)
    software_licence_enc=models.BinaryField(null=True, editable=False)
    bootstrap_sha256=models.CharField(max_length=64,blank=True)
    authorized_user_ids=models.JSONField(default=list,blank=True)
    offline_hours=models.PositiveSmallIntegerField(default=72)
    enrolled_at=models.DateTimeField(default=timezone.now)
    credential_rotated_at=models.DateTimeField(null=True,blank=True)
    last_contact_at=models.DateTimeField(null=True,blank=True)
    last_reported_pending=models.PositiveIntegerField(null=True,blank=True)
    revoked_at=models.DateTimeField(null=True,blank=True)
    revocation_reason=models.CharField(max_length=500,blank=True)

    class Meta:
        constraints=[models.UniqueConstraint(fields=["branch"],condition=models.Q(revoked_at__isnull=True),name="uniq_live_agency_installation"),
            models.UniqueConstraint(fields=["company","reference_namespace"],condition=~models.Q(reference_namespace=""),name="uniq_agency_reference_namespace")]

    def save(self,*args,**kwargs):
        if not self._state.adding:
            old=type(self).objects.filter(pk=self.pk).values_list("reference_namespace",flat=True).first()
            if old and old!=self.reference_namespace:raise ValidationError("Agency reference namespace is immutable")
        return super().save(*args,**kwargs)


class PairingCode(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    company=models.ForeignKey("core.Company",on_delete=models.PROTECT)
    branch=models.ForeignKey("core.Branch",on_delete=models.PROTECT)
    created_by=models.ForeignKey("iam.User",on_delete=models.PROTECT)
    company_url=models.CharField(max_length=300)
    code_digest=models.CharField(max_length=64,unique=True,editable=False)
    purpose=models.CharField(max_length=10,default="ENROLL")
    installation=models.ForeignKey(AgencyInstallation,null=True,blank=True,on_delete=models.PROTECT)
    offline_hours=models.PositiveSmallIntegerField(default=72)
    read_entities=models.JSONField(default=list)
    write_entities=models.JSONField(default=list)
    created_at=models.DateTimeField(default=timezone.now)
    expires_at=models.DateTimeField()
    consumed_at=models.DateTimeField(null=True,blank=True)
    revoked_at=models.DateTimeField(null=True,blank=True)


class BranchModuleLicence(models.Model):
    branch = models.ForeignKey("core.Branch", on_delete=models.CASCADE)
    code = models.CharField(max_length=20)
    licence_key_enc = models.BinaryField(editable=False)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["branch", "code"], name="uniq_branch_module_licence")]
