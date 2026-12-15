# core.ExchangeRate

A dated currency conversion rate. Currency.rate selects the latest eligible rate rather than overwriting rate history.

[Pilotis / shared foundation](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `core_exchangerate`.
- Source: [Declaration](../../../../apps/core/models.py#L172).
- Default ordering: `["-valid_from"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [currency](currency.md) | `ForeignKey` | Links this core.ExchangeRate record to its associated Devise (core.Currency). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [rate](rate.md) | `DecimalField` | The conversion factor from this currency to the company-local monetary basis. A local currency is treated as one by Currency.rate. |
| [valid_from](valid_from.md) | `DateTimeField` | The beginning of the period in which this rate/rule/plan can be selected. |
| [source](source.md) | `CharField` | Whether the dated rate was entered manually or obtained through the configured BEAC source. |
| [user](user.md) | `ForeignKey` | The user who recorded the dated currency rate, where an actor is available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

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
