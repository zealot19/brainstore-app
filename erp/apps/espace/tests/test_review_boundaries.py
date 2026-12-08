"""User preferences and calendar parameters must not break authenticated pages."""
import pytest

from apps.iam.models import User
from conftest import H


@pytest.mark.parametrize("field,value", [
    ("timezone", "Invalid/Timezone"),
    ("language", "xx"),
    ("preferred_module", "NOT_INSTALLED"),
])
def test_invalid_preferences_are_rejected_atomically(admin_client, field, value):
    user = User.objects.get(username="admin")
    before = (user.language, user.timezone, user.preferred_module)
    data = {"what": "prefs", "language": "en-GB", "timezone": "Africa/Douala", "preferred_module": ""}
    data[field] = value
    response = admin_client.post("/moi/profil/", data, **H)
    assert response.status_code == 422
    user.refresh_from_db()
    assert (user.language, user.timezone, user.preferred_module) == before
    assert admin_client.get("/moi/profil/").status_code == 200


@pytest.mark.parametrize("query", ["y=oops&m=12", "y=2026&m=oops", "y=0&m=1", "y=10000&m=12",
                                        "y=1&m=1", "y=9999&m=12", "day=0001-01-01", "day=9999-12-31"])
def test_bad_calendar_parameters_fall_back_to_usable_month(admin_client, query):
    response = admin_client.get(f"/moi/calendrier/?{query}")
    assert response.status_code == 200
    assert response.context["grid"]


def test_legacy_invalid_timezone_does_not_lock_user_out(admin_client):
    User.objects.filter(username="admin").update(timezone="Invalid/Timezone")
    assert admin_client.get("/moi/profil/").status_code == 200
