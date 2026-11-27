"""Contexte de la requête courante (thread-local).

Permet aux couches modèle/service de connaître l'utilisateur, la société, l'agence
et l'identifiant de corrélation sans les passer partout (created_by, audit…).
"""
import contextlib
import uuid
from threading import local

_state = local()


def set_request(request):
    _state.request = request
    _state.request_id = uuid.uuid4()


def clear():
    for k in ("request", "request_id", "user", "company"):
        if hasattr(_state, k):
            delattr(_state, k)


def get_request():
    return getattr(_state, "request", None)


def get_request_id():
    return getattr(_state, "request_id", None)


def get_user():
    u = getattr(_state, "user", None)
    if u is not None:
        return u
    req = get_request()
    user = getattr(req, "user", None) if req is not None else None
    return user if getattr(user, "is_authenticated", False) else None


def get_company():
    c = getattr(_state, "company", None)
    if c is not None:
        return c
    req = get_request()
    return getattr(req, "company", None) if req is not None else None


@contextlib.contextmanager
def acting_as(user=None, company=None):
    """Exécute un bloc au nom d'un utilisateur/société (commandes, tâches de fond)."""
    prev_u, prev_c = getattr(_state, "user", None), getattr(_state, "company", None)
    _state.user, _state.company = user, company
    try:
        yield
    finally:
        _state.user, _state.company = prev_u, prev_c
