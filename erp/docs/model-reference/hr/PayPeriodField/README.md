# hr.PayPeriodField

Abstract YYYY-MM selection for an HR event paid through a particular payroll month.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **abstract base**.
- Table name metadata: `hr_payperiodfield` (no standalone table for this abstract base).
- Source: [Declaration](../../../../apps/hr/models.py#L672).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [pay_period](pay_period.md) | `CharField` | The YYYY-MM payroll month to which this HR event’s salary-paid effect is assigned. |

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
