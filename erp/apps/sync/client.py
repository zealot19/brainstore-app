"""Tiny HTTP client for inter-instance sync calls (stdlib urllib)."""
import json
import urllib.request
from urllib.error import HTTPError


class NoSyncRedirect(urllib.request.HTTPRedirectHandler):
    """A scoped Bearer credential must never follow a server redirect."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise HTTPError(req.full_url, code, "Sync redirect refused", headers, fp)


def request_json(url, token, method="GET", body=None, timeout=30):
    from apps.sync.schema import schema_fingerprint
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        url, data=data, method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "X-Schema-Version": schema_fingerprint(),
        },
    )
    with urllib.request.build_opener(NoSyncRedirect()).open(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode() or "{}")
