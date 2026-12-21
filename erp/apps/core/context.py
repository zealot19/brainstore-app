"""Identité de requête isolée par tâche et par thread pour les services/audits."""
import contextlib
from contextvars import ContextVar
import uuid

_UNSET = object()

_request = ContextVar("brainstore_request", default=None)
_request_id = ContextVar("brainstore_request_id", default=None)
_user = ContextVar("brainstore_actor", default=_UNSET)
_company = ContextVar("brainstore_company", default=_UNSET)


def set_request(request):
    _request.set(request)
    _request_id.set(uuid.uuid4())


def clear():
    _request.set(None)
    _request_id.set(None)
    _user.set(_UNSET)
    _company.set(_UNSET)


def get_request():
    return _request.get()


def get_request_id():
    return _request_id.get()


def get_user():
    user = _user.get()
    if user is not _UNSET:
        return user
    request = get_request()
    user = getattr(request, "user", None) if request is not None else None
    return user if getattr(user, "is_authenticated", False) else None


def get_company():
    company = _company.get()
    if company is not _UNSET:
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


@contextlib.contextmanager
def request_context(request):
    """A request overrides inherited service actors, then restores all tokens."""
    request_token = _request.set(request)
    id_token = _request_id.set(uuid.uuid4())
    user_token = _user.set(_UNSET)
    company_token = _company.set(_UNSET)
    try:
        yield
    finally:
        _company.reset(company_token)
        _user.reset(user_token)
        _request_id.reset(id_token)
        _request.reset(request_token)
