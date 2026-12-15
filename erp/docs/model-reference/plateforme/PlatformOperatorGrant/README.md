# plateforme.PlatformOperatorGrant

An explicit, instance-local grant of platform-level authority, separate from company profiles.

[Pilotis / modules and platform](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `plateforme_platformoperatorgrant`.
- Source: [Declaration](../../../../apps/plateforme/models.py#L193).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [user](user.md) | `OneToOneField` | The account explicitly granted instance-local platform authority, separate from tenant profiles. |
| [granted_at](granted_at.md) | `DateTimeField` | When explicit instance-local platform-operator authority was granted. |
| [credential_fingerprint](credential_fingerprint.md) | `CharField` | A fingerprint identifying the credential associated with the operator grant; it is not that credential’s secret. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [fingerprint()](../../../../apps/plateforme/models.py#L201).
- [bind_credentials()](../../../../apps/plateforme/models.py#L206).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
