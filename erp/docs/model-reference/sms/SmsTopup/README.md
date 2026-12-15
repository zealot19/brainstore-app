# sms.SmsTopup

An auditable application SMS-credit top-up with before/after balance and payment reference.

[Transvia / SMS](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sms_smstopup`.
- Source: [Declaration](../../../../apps/sms/models.py#L36).
- Default ordering: `["-at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [account](account.md) | `ForeignKey` | The actual ledger Account posted by this entry line, subject to posting eligibility and journal/template restrictions. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |
| [balance_before](balance_before.md) | `IntegerField` | The application SMS-credit balance captured immediately before the top-up. |
| [quantity](quantity.md) | `IntegerField` | The number of units/SMS/pieces recorded by this operation; the owning model defines the unit. |
| [balance_after](balance_after.md) | `IntegerField` | The application SMS-credit balance captured immediately after the top-up. |
| [amount_paid](amount_paid.md) | `PositiveIntegerField` | The payment amount recorded as evidence for this application SMS-credit top-up; this field alone does not execute a provider purchase. |
| [reference](reference.md) | `CharField` | The source voucher, receipt or external reference used to reconcile this record with supporting evidence. |
| [user](user.md) | `ForeignKey` | The user who recorded the SMS-credit top-up. |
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
