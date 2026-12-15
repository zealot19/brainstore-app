# auth.Permission

Django’s framework model permission identified by content type and codename.

[Django framework / permissions](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `auth_permission`.
- Source: [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L39).
- Default ordering: `["content_type__app_label", "content_type__model", "codename"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `AutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [content_type](content_type.md) | `ForeignKey` | Links this auth.Permission record to its associated type de contenu (contenttypes.ContentType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [codename](codename.md) | `CharField` | Django permission’s machine-readable action code within its content type. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

Unique-together groups: `[["content_type", "codename"]]`.


## Declared model methods

- [__str__()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L79).
- [natural_key()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L82).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [auth.Group.permissions](../Group/permissions.md)
- [auth.Group_permissions.permission](../Group_permissions/permission.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
