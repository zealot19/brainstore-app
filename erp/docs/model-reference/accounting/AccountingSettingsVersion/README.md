# accounting.AccountingSettingsVersion

A historical saved accounting-settings snapshot.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_accountingsettingsversion`.
- Source: [Declaration](../../../../apps/accounting/models.py#L59).
- Default ordering: `["-at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [settings](settings.md) | `ForeignKey` | Links this accounting.AccountingSettingsVersion record to its associated Paramétrage comptable (accounting.AccountingSettings). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [data](data.md) | `JSONField` | The serialized settings values captured at this saved revision, so later configuration changes can be compared with their historical state. |
| [user](user.md) | `ForeignKey` | The user who saved this accounting-settings revision. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |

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
