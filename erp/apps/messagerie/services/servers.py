"""Tests de connexion IMAP/POP + SMTP (délai 10 s) et synchronisation IMAP."""
import email
import imaplib
import poplib
import smtplib
import socket
import ssl
from email.header import decode_header, make_header
from email.utils import parsedate_to_datetime

from django.utils import timezone

from apps.audit.services import emit
from apps.messagerie.models import MailAccount, MailMessage, MailServer

TIMEOUT = 10


def _ctx(cert):
    if cert == "VALID":
        return ssl.create_default_context()
    c = ssl.create_default_context()
    c.check_hostname = False
    c.verify_mode = ssl.CERT_NONE
    return c


def _incoming(server, account=None):
    """Ouvre la réception ; authentifie si un compte est fourni."""
    if server.in_protocol == "IMAP":
        if server.in_certificate == "NONE":
            conn = imaplib.IMAP4(server.in_host, server.in_port, timeout=TIMEOUT)
        else:
            conn = imaplib.IMAP4_SSL(server.in_host, server.in_port, ssl_context=_ctx(server.in_certificate),
                                     timeout=TIMEOUT)
        if account is not None:
            conn.login(account.login or account.email, account.get_password())
        return conn
    if server.in_certificate == "NONE":
        conn = poplib.POP3(server.in_host, server.in_port, timeout=TIMEOUT)
    else:
        conn = poplib.POP3_SSL(server.in_host, server.in_port, context=_ctx(server.in_certificate), timeout=TIMEOUT)
    if account is not None:
        conn.user(account.login or account.email)
        conn.pass_(account.get_password())
    return conn


def _close_in(server, conn):
    try:
        conn.logout() if server.in_protocol == "IMAP" else conn.quit()
    except Exception:
        pass


def smtp_connection(server):
    if server.out_kind != "SMTP":
        return None
    if server.out_secure and server.out_port == 465:
        return smtplib.SMTP_SSL(server.out_host, server.out_port, timeout=TIMEOUT, context=_ctx("VALID"))
    conn = smtplib.SMTP(server.out_host, server.out_port or 25, timeout=TIMEOUT)
    conn.ehlo()
    if server.out_secure:
        conn.starttls(context=_ctx("VALID"))
        conn.ehlo()
    return conn


def _describe(e):
    if isinstance(e, socket.timeout):
        return "délai dépassé (10 s)"
    if isinstance(e, socket.gaierror):
        return "serveur introuvable (DNS)"
    if isinstance(e, ConnectionRefusedError):
        return "connexion refusée"
    if isinstance(e, ssl.SSLError):
        return f"erreur TLS : {e.reason or e}"
    if isinstance(e, (imaplib.IMAP4.error, poplib.error_proto, smtplib.SMTPAuthenticationError)):
        return "authentification refusée"
    return str(e) or e.__class__.__name__


def test_server(server: MailServer):
    """Réception (avec le 1er compte actif s'il existe) + envoi (EHLO/NOOP)."""
    account = server.accounts.filter(is_active=True).first()
    parts = []
    try:
        conn = _incoming(server, account)
        _close_in(server, conn)
        parts.append(f"{server.in_protocol} {server.in_port}")
        if server.out_kind == "SMTP":
            s = smtp_connection(server)
            s.noop()
            s.quit()
            parts.append(f"SMTP {server.out_port}")
        server.status, server.last_error = MailServer.OK, ""
        result = " et ".join(parts) + " joignables"
    except Exception as e:
        server.status, server.last_error = MailServer.ERROR, _describe(e)
        result = f"Connexion impossible : {server.last_error}"
    server.last_test_at = timezone.now()
    server.save(update_fields=["status", "last_error", "last_test_at"])
    emit("ADMIN", "messagerie", "update", obj=server, label=f"Test du serveur {server.name} : {server.get_status_display()}",
         status="SUCCESS" if server.status == MailServer.OK else "ERROR", response={"result": result})
    if server.status == MailServer.ERROR:
        from apps.core.services.notifications import notify_admins
        notify_admins(server.company, "MAIL_SERVER_DOWN", f"Serveur de messagerie injoignable : {server.name}",
                      server.last_error, link="/messagerie/serveurs/")
    return server.status == MailServer.OK, result


def test_account(account: MailAccount):
    try:
        conn = _incoming(account.server, account)
        _close_in(account.server, conn)
        if account.server.out_kind == "SMTP":
            s = smtp_connection(account.server)
            s.login(account.login or account.email, account.get_password())
            s.quit()
        account.last_error = ""
        ok, result = True, f"Authentification réussie · {account.email}"
    except Exception as e:
        account.last_error = _describe(e)
        ok, result = False, f"Connexion impossible : {account.last_error}"
    account.last_test_at = timezone.now()
    account.save(update_fields=["last_error", "last_test_at"])
    emit("ADMIN", "messagerie", "update", obj=account, label=f"Test du compte {account.email}",
         status="SUCCESS" if ok else "ERROR", response={"result": result})
    return ok, result


def _dec(v):
    try:
        return str(make_header(decode_header(v or "")))
    except Exception:
        return v or ""


def _text_of(msg):
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain" and not part.get_filename():
                return (part.get_payload(decode=True) or b"").decode(part.get_content_charset() or "utf-8", "replace")
        return ""
    return (msg.get_payload(decode=True) or b"").decode(msg.get_content_charset() or "utf-8", "replace")


def sync_account(account: MailAccount, limit=50):
    """Synchronisation incrémentale IMAP (en-têtes + texte), par UID."""
    if account.server.in_protocol != "IMAP":
        return 0
    conn = _incoming(account.server, account)
    try:
        conn.select("INBOX", readonly=True)
        typ, data = conn.uid("search", None, f"UID {account.last_uid + 1}:*")
        uids = sorted(int(x) for x in (data[0] or b"").split() if int(x) > account.last_uid)[:limit]
        n = 0
        for uid in uids:
            typ, parts = conn.uid("fetch", str(uid), "(BODY.PEEK[] FLAGS)")
            raw = next((p[1] for p in parts if isinstance(p, tuple)), None)
            if not raw:
                break  # Ne jamais avancer au-delà d'un message non récupéré.
            m = email.message_from_bytes(raw)
            body = _text_of(m)
            try:
                sent = parsedate_to_datetime(m.get("Date"))
            except Exception:
                sent = timezone.now()
            MailMessage.objects.update_or_create(
                account=account, folder="INBOX", uid=uid,
                defaults={"message_id": m.get("Message-ID", "")[:255], "from_addr": _dec(m.get("From")),
                          "to_addrs": _dec(m.get("To")), "cc_addrs": _dec(m.get("Cc")),
                          "subject": _dec(m.get("Subject"))[:255], "sent_at": sent, "body": body,
                          "snippet": body.strip().replace("\n", " ")[:200],
                          "has_attachments": any(p.get_filename() for p in m.walk())})
            n += 1
            account.last_uid = uid
        account.last_sync_at = timezone.now()
        account.save(update_fields=["last_uid", "last_sync_at"])
        return n
    finally:
        _close_in(account.server, conn)
