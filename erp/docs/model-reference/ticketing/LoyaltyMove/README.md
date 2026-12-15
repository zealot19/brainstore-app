# ticketing.LoyaltyMove

A signed points adjustment with its reason and optional originating ticket.

[Transvia / passenger sales](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `ticketing_loyaltymove`.
- Source: [Declaration](../../../../apps/ticketing/models.py#L37).
- Default ordering: `["-at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [customer](customer.md) | `ForeignKey` | Links this ticketing.LoyaltyMove record to its associated customer (ticketing.Customer). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [ticket](ticket.md) | `ForeignKey` | Links this ticketing.LoyaltyMove record to its associated ticket (ticketing.Ticket). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [points](points.md) | `IntegerField` | The signed loyalty-point change for this event; positive and negative adjustments affect the customer’s balance in opposite directions. |
| [reason](reason.md) | `CharField` | The recorded business reason for this decision, movement or adjustment. |
| [note](note.md) | `CharField` | A short contextual note recorded with this event or action. |
| [user](user.md) | `ForeignKey` | The user associated with this points adjustment/redemption, if recorded. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |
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
