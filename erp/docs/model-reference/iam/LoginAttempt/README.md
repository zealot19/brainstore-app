# iam.LoginAttempt

An authentication attempt and outcome, used for security tracing.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_loginattempt`.
- Source: [Declaration](../../../../apps/iam/models.py#L289).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [username](username.md) | `CharField` | The account login name or a snapshot of that name in security/audit evidence, according to the owning model. |
| [ip](ip.md) | `GenericIPAddressField` | The client/network address recorded for security/request traceability. It is evidence of the observed connection, not guaranteed physical location. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |
| [success](success.md) | `BooleanField` | Whether the recorded authentication attempt succeeded. |
| [reason](reason.md) | `CharField` | The recorded business reason for this decision, movement or adjustment. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
