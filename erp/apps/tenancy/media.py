"""Private FileField downloads require a known owner and the parent permissions."""
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, SuspiciousFileOperation, ValidationError
from django.db.models import Q
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404

from .context import current_scope
from .storage import media_root, private_path


def _need(request, code):
    if not request.user.has_priv(code):
        raise PermissionDenied


def _owner(request):
    from apps.core.models import CompanyOwnership
    return CompanyOwnership.objects.filter(company=request.company, owner=request.user).exists()


def _resolve(request, name):
    company, user = request.company, request.user
    if name.startswith("attachments/"):
        from apps.core.models import Attachment
        from apps.ui.views import _target
        obj = get_object_or_404(Attachment, company=company, file=name)
        _target(request, obj.object_type, obj.object_id)
        return obj.file, obj.file_name, False
    if name.startswith("hr/documents/"):
        _need(request, "HRPAYROLL.personnel.read")
        from apps.hr.models import PersonDocument
        from apps.hr.screens import PersonScreen
        obj = get_object_or_404(PersonDocument, person__company=company, file=name)
        PersonScreen().get_object(request, obj.person_id)
        return obj.file, obj.file_name, False
    if name.startswith("company/logo/"):
        from apps.core.models import CompanySettings
        obj = get_object_or_404(CompanySettings, company=company, logo=name)
        return obj.logo, obj.logo.name.rsplit("/", 1)[-1], True
    if name.startswith("documents/print/"):
        from apps.documents.models import PrintSettings
        obj = get_object_or_404(PrintSettings.objects.filter(Q(logo=name)|Q(watermark=name)), company=company)
        field = obj.logo if obj.logo.name == name else obj.watermark
        return field, name.rsplit("/", 1)[-1], True
    if name.startswith("avatars/"):
        from apps.iam.models import User
        obj = get_object_or_404(User, company=company, avatar=name)
        if obj.pk != user.pk:
            _need(request, "ADMIN.utilisateurs.read")
        return obj.avatar, name.rsplit("/", 1)[-1], True
    if name.startswith("mail/"):
        from apps.messagerie.models import MailAttachment
        # Same mailbox ownership rule as the personal mail client, including
        # when a company administrator is looking at another employee.
        obj = get_object_or_404(MailAttachment, message__account__company=company,
                                message__account__user=user, file=name)
        return obj.file, obj.file_name, False
    if name.startswith("imports/"):
        from apps.dataio.models import ImportJob
        _need(request, "ADMIN.routines.import")
        query = ImportJob.objects.filter(routine__company=company, file=name)
        if not _owner(request):
            query = query.filter(user=user)
        obj = get_object_or_404(query)
        return obj.file, obj.file_name, False
    if name.startswith("audit/"):
        from apps.audit.models import AuditEvent
        _need(request, "ADMIN.historique.read")
        obj = get_object_or_404(AuditEvent, company=company, file=name)
        if not _owner(request):
            if not obj.object_type or not obj.object_id:
                raise PermissionDenied
            from apps.ui.views import _target
            _target(request, obj.object_type, obj.object_id)
        return obj.file, name.rsplit("/", 1)[-1], False
    raise Http404


@login_required
def private_file(request, name):
    scope = current_scope()
    if scope is None or scope.mode != "tenant":
        raise Http404
    try:
        private_path(media_root(), name)
        field, filename, image = _resolve(request, name)
        stream = field.open("rb")
    except (SuspiciousFileOperation, OSError, ValueError, ValidationError):
        raise Http404 from None
    response = FileResponse(stream, as_attachment=not image, filename=filename)
    response["Cache-Control"] = "private, no-store"
    response["X-Content-Type-Options"] = "nosniff"
    response["Content-Security-Policy"] = "default-src 'none'; sandbox"
    return response
