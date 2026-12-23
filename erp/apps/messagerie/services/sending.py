"""Envoi : e-mails (SMTP du compte choisi) et messages internes (sans SMTP)."""
from django.core.mail import EmailMessage, get_connection
from apps.tenancy import db as transaction
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.messagerie.models import InternalMessage, InternalRecipient, MailAccount, MailMessage

MAX_ATTACH = 10 * 1024 * 1024


def _connection(account):
    srv = account.server
    if srv.out_kind != "SMTP":
        return get_connection("django.core.mail.backends.smtp.EmailBackend", host="localhost", port=25)
    return get_connection("django.core.mail.backends.smtp.EmailBackend", host=srv.out_host, port=srv.out_port,
                          username=account.login or account.email, password=account.get_password(),
                          use_ssl=bool(srv.out_secure and srv.out_port == 465),
                          use_tls=bool(srv.out_secure and srv.out_port != 465), timeout=10)


def split_addrs(s):
    return [a.strip() for a in (s or "").replace(";", ",").split(",") if a.strip()]


def send_mail(account: MailAccount, to, cc="", bcc="", subject="", body="", files=()):
    to_l, cc_l, bcc_l = split_addrs(to), split_addrs(cc), split_addrs(bcc)
    if not to_l:
        raise BusinessError("MAIL_RECIPIENT", field="to")
    if sum(getattr(f, "size", 0) for f in files) > MAX_ATTACH:
        raise BusinessError("MAIL_ATTACH_SIZE", field="files")
    msg = EmailMessage(subject or "(sans objet)", body, account.email, to_l, bcc_l, cc=cc_l,
                       connection=_connection(account))
    for f in files:
        msg.attach(f.name, f.read(), getattr(f, "content_type", None))
    try:
        msg.send(fail_silently=False)
    except Exception as e:
        from apps.messagerie.services.servers import _describe
        raise BusinessError("MAIL_CONNECT", detail=_describe(e))
    return MailMessage.objects.create(account=account, folder="SENT", from_addr=account.email, to_addrs=", ".join(to_l),
                                      cc_addrs=", ".join(cc_l), bcc_addrs=", ".join(bcc_l), subject=subject or "(sans objet)",
                                      body=body, snippet=body.strip().replace("\n", " ")[:200], seen=True,
                                      has_attachments=bool(files))


def save_mail_draft(account, to, cc, subject, body):
    return MailMessage.objects.create(account=account, folder="DRAFTS", from_addr=account.email, to_addrs=to,
                                      cc_addrs=cc, subject=subject or "(sans objet)", body=body, seen=True,
                                      snippet=(body or "").strip().replace("\n", " ")[:200])


@transaction.atomic
@transaction.atomic
def send_internal(sender, to, cc="", subject="", body="", draft=False, files=(), keep=()):
    """files: uploaded files to attach; keep: attachments carried over from the draft being sent."""
    from apps.iam.models import User
    files = [f for f in files if f]
    if sum(getattr(f, "size", 0) for f in files) + sum(a.size for a in keep) > MAX_ATTACH:
        raise BusinessError("MAIL_ATTACH_SIZE", field="files")
    names = split_addrs(to) + split_addrs(cc)
    if not names and not draft:
        raise BusinessError("MAIL_RECIPIENT", field="to")
    users = {}
    for kind, lst in ((InternalRecipient.TO, split_addrs(to)), (InternalRecipient.CC, split_addrs(cc))):
        for n in lst:
            u = User.objects.filter(company=sender.company).filter(username__iexact=n).first() or \
                User.objects.filter(company=sender.company, work_email__iexact=n).first()
            if u is None and not draft:
                raise BusinessError("MAIL_CONNECT", detail=f"destinataire interne inconnu : {n}")
            if u is not None:
                users[u.pk] = (u, kind)
    m = InternalMessage.objects.create(company=sender.company, sender=sender, subject=subject or "(sans objet)",
                                       body=body, is_draft=draft)
    _attach_internal(sender, m, files, keep)
    for u, kind in users.values():
        InternalRecipient.objects.create(message=m, user=u, kind=kind)
        if not draft:
            from apps.core.services.notifications import notify
            notify(sender.company, u, "NEW_MESSAGE", f"Message de {sender.username} : {m.subject}",
                   link=f"/moi/messagerie/?folder=INTERNAL&m=i{m.pk}")
    return m


def _attach_internal(sender, message, files, keep):
    """Store uploads as company attachments of the message (QA DEF-24); same quota as other uploads."""
    import mimetypes
    from apps.core.models import Attachment
    from apps.plateforme.models import InstalledModule
    label = InternalMessage._meta.label_lower
    if files:
        adm = InstalledModule.objects.filter(company=sender.company, code="ADMIN").first()
        if adm and adm.quota_max_mb and adm.storage_used_bytes + sum(f.size for f in files) > adm.quota_max_mb * 1048576:
            raise BusinessError("QUOTA_EXCEEDED", field="files")
    for f in files:
        a = Attachment(company=sender.company, object_type=label, object_id=message.pk, file_name=f.name[:200],
                       size=f.size, mime=getattr(f, "content_type", "") or mimetypes.guess_type(f.name)[0] or "",
                       uploaded_by=sender)
        a.file.save(f.name, f, save=True)
        message.attachments.add(a)
    for a in keep:
        Attachment.objects.filter(pk=a.pk).update(object_id=message.pk)
        message.attachments.add(a)


def send_system_mail(company, to, subject, body):
    """mail.send() des autres modules : compte système actif, sinon False."""
    acc = MailAccount.objects.filter(company=company, is_system=True, is_active=True).select_related("server").first()
    if acc is None:
        return False
    try:
        send_mail(acc, ", ".join(to), subject=subject, body=body)
        return True
    except BusinessError:
        return False
