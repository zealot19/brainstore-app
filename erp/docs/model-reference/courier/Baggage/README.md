# courier.Baggage

Baggage accompanying a trip/passenger, its collected price and withdrawal evidence.

[Transvia / baggage and parcels](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `courier_baggage`.
- Source: [Declaration](../../../../apps/courier/models.py#L14).
- Default ordering: `["-created_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [updated_by](updated_by.md) | `ForeignKey` | The most recently recorded modifying user; BaseModel takes it from the current request context when available. |
| [version](version.md) | `PositiveIntegerField` | The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock. |
| [is_deleted](is_deleted.md) | `BooleanField` | Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row. |
| [deleted_at](deleted_at.md) | `DateTimeField` | When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [trip](trip.md) | `ForeignKey` | Links this courier.Baggage record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [ticket](ticket.md) | `ForeignKey` | Links this courier.Baggage record to its associated ticket (ticketing.Ticket). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [owner_name](owner_name.md) | `CharField` | The baggage owner’s name recorded on the registration/label. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [type](type.md) | `ForeignKey` | Links this courier.Baggage record to its associated parcel type (transport.ParcelType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [volume_m3](volume_m3.md) | `DecimalField` | The recorded volume in cubic metres used for category limits and freight/baggage handling. |
| [count](count.md) | `PositiveSmallIntegerField` | The total number of pieces in the baggage/parcel registration. |
| [weight_kg](weight_kg.md) | `DecimalField` | The mass normalized to kilograms for limits/pricing, distinct from any originally entered unit. |
| [declared_value](declared_value.md) | `PositiveIntegerField` | The sender/owner’s declared value of the goods, used in configured pricing and evidence. |
| [price](price.md) | `PositiveIntegerField` | The price charged or offered by this item/rule. Model context determines whether it is a unit price, fixed fare or total fee. |
| [description](description.md) | `CharField` | Additional descriptive information explaining the record beyond its short name or code. |
| [payment_mode](payment_mode.md) | `CharField` | The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [withdrawn_at](withdrawn_at.md) | `DateTimeField` | When the baggage withdrawal was recorded. |
| [withdrawn_by_id_number](withdrawn_by_id_number.md) | `CharField` | The identity-document number recorded when baggage was released. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_baggage_number

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_baggage_number",
  "fields": [
    "company",
    "number"
  ],
  "definition": {
    "name": "uniq_baggage_number",
    "fields": [
      "company",
      "number"
    ]
  }
}
```


## Declared model methods

- [get_payment_mode_display()](../../../../apps/courier/models.py#L42).
- [__str__()](../../../../apps/courier/models.py#L46).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [treasury.Payment.baggage](../../treasury/Payment/baggage.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
