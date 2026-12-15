# auth.Group

Django’s framework permission group; application company profiles are separate iam.Profile records.

[Django framework / permissions](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `auth_group`.
- Source: [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L102).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `AutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [permissions](permissions.md) | `ManyToManyField` | Links this auth.Group record to its associated permission (auth.Permission). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L133).
- [natural_key()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L136).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [auth.Group_permissions.group](../Group_permissions/group.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
