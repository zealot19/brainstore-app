# iam.PasswordResetToken

A hashed, expiring, single-use token record for account activation or password reset.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_passwordresettoken`.
- Source: [Declaration](../../../../apps/iam/models.py#L298).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [user](user.md) | `ForeignKey` | The user whose activation/password-reset flow this expiring token authorizes. |
| [token_hash](token_hash.md) | `CharField` | The hash of the reset/activation bearer token; the original token is not stored as recoverable plaintext here. |
| [purpose](purpose.md) | `CharField` | Distinguishes a password-reset token from an activation token so the consumer applies the appropriate account workflow. |
| [expires_at](expires_at.md) | `DateTimeField` | The expiration timestamp after which this temporary token, hold, booking job or entitlement must no longer be treated as current. |
| [used_at](used_at.md) | `DateTimeField` | When the reset/activation token was consumed; a used token must not be reused. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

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
