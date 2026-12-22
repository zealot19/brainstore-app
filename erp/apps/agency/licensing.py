"""Verify device grants from protected files without vendor issuer secrets."""
import json
import os
from pathlib import Path
import stat
from uuid import UUID
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured, PermissionDenied
from apps.plateforme.services.agency_entitlements import verify_agency_grant


def _read(root,name):
    # Windows ACLs are established by native setup. POSIX development/test roots
    # and files must be private; neither platform follows symbolic file links.
    if not root.is_absolute() or root.is_symlink() or not root.is_dir():
        raise PermissionDenied('Private instance directory required')
    if os.name!='nt' and stat.S_IMODE(root.stat().st_mode)&0o077:
        raise PermissionDenied('Private instance directory required')
    path=root/name
    if path.is_symlink():
        raise PermissionDenied('Symbolic entitlement files refused')
    descriptor=os.open(path,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0))
    with os.fdopen(descriptor,'rb') as source:
        info=os.fstat(source.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_size>32768:
            raise PermissionDenied('Invalid entitlement file')
        if os.name!='nt' and stat.S_IMODE(info.st_mode)&0o077:
            raise PermissionDenied('Private entitlement file required')
        return source.read(32769).decode('utf-8')


def agency_grant(company_id=None):
    """Return a verified current grant, or None on every expected access failure.

    Files are reread on each evaluation: no cache may outlive expiry or a pin
    change. Only trusted HTTPS enrollment writes the initial pinned public key.
    """
    try:
        if not getattr(settings,'AGENCY_MODE',False) or getattr(settings,'AGENCY_INSTANCE',{}).get('state')!='READY':
            return None
        company=UUID(str(getattr(settings,'AGENCY_COMPANY_ID','')))
        branch=UUID(str(getattr(settings,'NODE_AGENCY_ID','')))
        installation=UUID(str(getattr(settings,'AGENCY_INSTALLATION_ID','')))
        if company_id is not None and str(company_id)!=str(company):
            return None
        root=Path(getattr(settings,'AGENCY_DATA_DIR',''))
        pin=_read(root,'pinned-public-key.txt').strip()
        document=json.loads(_read(root,'licence-grant.json'))
        return verify_agency_grant(document,company,branch,installation,pin)
    except (OSError,UnicodeError,ValueError,TypeError,KeyError,PermissionDenied,ImproperlyConfigured):
        return None


def local_module_status(company_id,modules):
    grant=agency_grant(company_id)
    granted=set(grant['modules']) if grant else set()
    return {module.code:(module.status if (module.code=='ADMIN' and module.is_system)
            or module.code in granted else 'UNINSTALLED') for module in modules}
