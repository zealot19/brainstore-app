# sessions.Session

Django’s signed/encoded server-side session data and expiry; application session tracking is in iam.UserSession.

[Django framework / session storage](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `django_session`.
- Source: [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/sessions/models.py#L8).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [session_key](session_key.md) | `CharField` | The framework’s unique session identifier used by the browser cookie to reference server-side state. It is a credential and must not be published. |
| [session_data](session_data.md) | `TextField` | Django’s encoded/signed serialized session state. It is not a readable JSON preference field and must be handled by the configured session backend. |
| [expire_date](expire_date.md) | `DateTimeField` | The framework session’s expiry timestamp, used to reject/prune expired server-side sessions. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [get_session_store_class()](../../../../.venv/lib/python3.14/site-packages/django/contrib/sessions/models.py#L29).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
