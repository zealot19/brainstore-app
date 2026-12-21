"""Identité de requête isolée par tâche et par thread pour les services/audits."""
import contextlib
from contextvars import ContextVar
import uuid

_request = ContextVar("brainstore_request", default=None)
_request_id = ContextVar("brainstore_request_id", default=None)
_user = ContextVar("brainstore_actor", default=None)
_company = ContextVar("brainstore_company", default=None)


def set_request(request):
    _request.set(request)
    _request_id.set(uuid.uuid4())


def clear():
    for variable in (_request, _request_id, _user, _company):
        variable.set(None)


def get_request():
    return _request.get()


def get_request_id():
    return _request_id.get()


def get_user():
    user = _user.get()
    if user is not None:
        return user
    request = get_request()
    user = getattr(request, "user", None) if request is not None else None
    return user if getattr(user, "is_authenticated", False) else None


def get_company():
    company = _company.get()
    if company is not None:
        return company
    request = get_request()
    return getattr(request, "company", None) if request is not None else None


@contextlib.contextmanager
def acting_as(user=None, company=None):
    """Identité temporaire restaurée même après exception ou contexte imbriqué."""
    user_token = _user.set(user)
    company_token = _company.set(company)
    try:
        yield
    finally:
        _company.reset(company_token)
        _user.reset(user_token)
