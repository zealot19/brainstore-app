"""Licensed installations receive the data of their own active product modules."""
from django.core.exceptions import PermissionDenied
from apps.agency.models import AgencyInstallation

_MODULE = {
    **dict.fromkeys(('transport', 'trips', 'fleet', 'ticketing', 'courier', 'treasury'), 'BOOKING'),
    'hr': 'HRPAYROLL', 'payroll': 'HRPAYROLL', 'business': 'BUSINESS', 'accounting': 'ACCOUNTING',
}
_ADMIN = {'core', 'iam', 'plateforme', 'espace', 'documents', 'dataio', 'audit', 'messagerie', 'contenttypes'}


def module_for(label):
    app = label.partition('.')[0]
    return 'ADMIN' if app in _ADMIN else _MODULE.get(app)


def restrict_peer(peer, modules):
    peer.licensed_modules = {'ADMIN', *modules}
    for field in ('read_entities', 'write_entities'):
        setattr(peer, field, [label for label in getattr(peer, field) if module_for(label) in peer.licensed_modules])


def authorize_cloud_sync(peer):
    device = AgencyInstallation.objects.filter(peer=peer).first()
    if device is None or not device.branch_licensing:
        return
    if device.revoked_at or device.state != 'READY':
        raise PermissionDenied
    from apps.agency.software import expiry_for
    from apps.plateforme.services.bundled import live_branch_licences
    expiry_for(device)
    restrict_peer(peer, live_branch_licences(peer.company, peer.branch))

def module_versions(peer, modules):
    """Opaque receipt identifies renewals even when the agency missed an expiry."""
    import hashlib
    from apps.agency.models import BranchModuleLicence
    return {row.code: hashlib.sha256(bytes(row.licence_key_enc)).hexdigest()
            for row in BranchModuleLicence.objects.filter(branch=peer.branch, code__in=modules)}
