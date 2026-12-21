"""audit.emit() — appelé par la couche service après chaque action métier.

Règles (§12.8) : les événements du module Administration et les événements de
sécurité sont TOUJOURS enregistrés ; ailleurs, seulement si un déclencheur ACTIF
correspond à (module, action) et que la fonction fait partie de ses fonctions.
"""
import json
import logging
import re

from django.conf import settings
from apps.tenancy.db import connection

from apps.core import context

log = logging.getLogger(__name__)
_SECRET = re.compile(r"^confirm$|password|passwd|secret|token|otp|recovery|payer|msisdn|licen[cs]e|iban|rib|cni|card|csrf", re.I)
_MAX = 16 * 1024


def sanitize(value):
    """Masque les clés sensibles (*** ) et tronque les charges > 16 Ko."""
    def walk(v):
        if isinstance(v, dict):
            return {k: ("***" if _SECRET.search(str(k)) else walk(x)) for k, x in v.items()}
        if isinstance(v, (list, tuple)):
            return [walk(x) for x in v]
        if isinstance(v, (str, int, float, bool)) or v is None:
            return v
        return str(v)
    out = walk(value or {})
    raw = json.dumps(out, ensure_ascii=False, default=str)
    if len(raw) > _MAX:
        return {"_truncated": True, "excerpt": raw[:_MAX]}
    return out


def _request_params(request):
    if request is None:
        return {}
    data = {}
    src = request.POST if request.method == "POST" else request.GET
    for k in src.keys():
        vals = src.getlist(k)
        data[k] = vals if len(vals) > 1 else vals[0]
    return data


def _site_name(company):
    s = getattr(company, "settings", None)
    return getattr(s, "replication_server_name", "") or ""


def matching_trigger(company, module, action, function):
    from apps.audit.models import AuditTrigger
    t = AuditTrigger.objects.filter(company=company, module_code=module, action=action,
                                    status=AuditTrigger.ACTIVE).first()
    if t and function in (t.functions or []):
        return t
    return None


def emit(module, action, function, obj=None, label="", status="SUCCESS", params=None, response=None,
         diff=None, user=None, security=False, company=None, file=None, force=False):
    from apps.audit.models import AuditEvent
    request = context.get_request()
    user = user or context.get_user()
    company = company or getattr(obj, "company", None) or context.get_company() or getattr(user, "company", None)
    if company is None:
        return None
    from apps.tenancy.support import current_support, audit_identity
    support = current_support()
    if support is not None:
        force = True
        user = support.user
    trigger = matching_trigger(company, module, action, function)
    if not (module == "ADMIN" or security or trigger or force):
        return None
    rep_out = "NONE"
    if trigger and trigger.replication in ("SEND", "BOTH") and getattr(settings, "SYNC_ENABLED", False):
        rep_out = "PENDING"
    p = _request_params(request)
    if params:
        p.update(params)
    if support is not None:
        p["support"] = audit_identity(support)
    ev = AuditEvent(
        company=company, site_name=_site_name(company), user=user if getattr(user, "pk", None) else None,
        username=getattr(user, "username", "") or "système", module_code=module, action=action,
        function=function, trigger=trigger, label=(label or (trigger.label if trigger else action))[:160],
        object_type=obj._meta.label_lower if obj is not None else "",
        object_id=str(getattr(obj, "pk", "") or "") if obj is not None else "",
        status=status, replication_out=rep_out, request_id=context.get_request_id(),
        url=(request.get_full_path()[:255] if request is not None else ""),
        user_agent=(request.META.get("HTTP_USER_AGENT", "")[:255] if request is not None else ""),
        ip=(request.META.get("REMOTE_ADDR") if request is not None else None),
        params=sanitize(p), response=sanitize(response or {}), diff=sanitize(diff or {}),
    )
    if getattr(settings, "AUDIT_CAPTURE_SQL", False) and connection.queries:
        ev.queries = "\n".join(q["sql"] for q in connection.queries[-30:])[:_MAX]
    if file is not None:
        ev.file = file
    try:
        ev.save()
    except Exception:  # l'audit ne doit jamais casser l'action métier
        log.exception("audit.emit a échoué")
        return None
    return ev


def history_for(obj, limit=30):
    from apps.audit.models import AuditEvent
    return AuditEvent.objects.filter(object_type=obj._meta.label_lower, object_id=str(obj.pk))[:limit]
