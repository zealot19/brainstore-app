"""Synthetic READY transition on disposable CI only; never a signed enrollment."""
import os
from pathlib import Path
import sys

if os.name!="nt" or os.environ.get("GITHUB_ACTIONS")!="true" or os.environ.get("RUNNER_ENVIRONMENT")!="github-hosted":
    raise RuntimeError("Disposable hosted Windows qualification only")
root=Path(sys.argv[1])
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
os.environ["BRAINSTORE_AGENCY_DATA_DIR"]=str(root)
os.environ["DJANGO_SETTINGS_MODULE"]="config.settings.agency"
import django
django.setup()
from apps.agency.runtime_setup import load_instance,write_instance
from apps.core.models import Company,CompanySettings,Branch
from apps.tenancy.context import tenant_scope,TenantScope
from apps.sync.capture import suspend_capture
from apps.tenancy import db
instance=load_instance(root)
if instance["state"]!="UNPAIRED":raise RuntimeError("Fresh unpaired qualification instance required")
with tenant_scope(TenantScope.agency()),suspend_capture(),db.atomic():
    if Company.objects.exists():raise RuntimeError("Qualification database is not empty")
    company=Company.objects.create(code="RESTART-QA")
    CompanySettings.objects.create(company=company,name="Synthetic restart qualification")
    branch=Branch.objects.create(company=company,code="QA",name="Restart test",city="Douala")
instance.update(state="READY",company_id=str(company.pk),branch_id=str(branch.pk),
    company_slug="restart-qa",company_url="https://example.invalid/restart-qa/")
write_instance(root,instance)
print("Synthetic READY transition written. No employee credential, pairing approval or licence grant was created.")
