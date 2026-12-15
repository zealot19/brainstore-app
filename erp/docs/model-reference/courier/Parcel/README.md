# courier.Parcel

A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.

[Transvia / baggage and parcels](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `courier_parcel`.
- Source: [Declaration](../../../../apps/courier/models.py#L50).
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
| [route](route.md) | `ForeignKey` | Links this courier.Parcel record to its associated route (transport.Route). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [to_station](to_station.md) | `ForeignKey` | Links this courier.Parcel record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [type](type.md) | `ForeignKey` | Links this courier.Parcel record to its associated parcel type (transport.ParcelType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [nature](nature.md) | `ForeignKey` | Links this courier.Parcel record to its associated parcel nature (transport.ParcelNature). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [sender_name](sender_name.md) | `CharField` | The parcel sender’s name preserved in registration and shipment evidence. |
| [sender_phone](sender_phone.md) | `CharField` | The sender’s telephone number used for shipment contact/notifications. |
| [sender_id_type](sender_id_type.md) | `CharField` | The type of identity document supplied by the parcel sender. |
| [sender_id_number](sender_id_number.md) | `CharField` | The sender’s identity-document number recorded for the parcel shipment. |
| [recipient_name](recipient_name.md) | `CharField` | The parcel/handover recipient’s name preserved for release evidence. |
| [recipient_phone](recipient_phone.md) | `CharField` | The destination recipient’s telephone number used for contact/notifications. |
| [recipient_id_number](recipient_id_number.md) | `CharField` | The identity-document number recorded for the parcel recipient. |
| [volume_m3](volume_m3.md) | `DecimalField` | The recorded volume in cubic metres used for category limits and freight/baggage handling. |
| [count](count.md) | `PositiveSmallIntegerField` | The total number of pieces in the baggage/parcel registration. |
| [declared_value](declared_value.md) | `PositiveIntegerField` | The sender/owner’s declared value of the goods, used in configured pricing and evidence. |
| [weight](weight.md) | `DecimalField` | The originally entered shipment weight before normalization to kilograms. |
| [weight_unit](weight_unit.md) | `CharField` | The unit in which shipment weight was entered; the service converts it to weight_kg. |
| [weight_kg](weight_kg.md) | `DecimalField` | The mass normalized to kilograms for limits/pricing, distinct from any originally entered unit. |
| [description](description.md) | `CharField` | Additional descriptive information explaining the record beyond its short name or code. |
| [content](content.md) | `CharField` | The parcel-content declaration recorded at registration, separate from operational notes and the nature category. |
| [price](price.md) | `PositiveIntegerField` | The price charged or offered by this item/rule. Model context determines whether it is a unit price, fixed fare or total fee. |
| [payment_mode](payment_mode.md) | `CharField` | The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [trip](trip.md) | `ForeignKey` | Links this courier.Parcel record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [delivered_count](delivered_count.md) | `PositiveSmallIntegerField` | The parcel pieces already handed over to recipients, distinct from pieces merely received at destination. |
| [received_count](received_count.md) | `PositiveSmallIntegerField` | The number of parcel pieces recorded as received and therefore eligible for subsequent handover. |
| [lost_count](lost_count.md) | `PositiveSmallIntegerField` | The number of parcel pieces reported lost rather than received/handed over. |
| [damaged_count](damaged_count.md) | `PositiveSmallIntegerField` | The parcel pieces recorded as damaged during destination reception. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [received_at](received_at.md) | `DateTimeField` | When the parcel reception was recorded at destination. |
| [delivered_at](delivered_at.md) | `DateTimeField` | When a delivery/handover completion timestamp was recorded for the parcel. |
| [delivered_to_name](delivered_to_name.md) | `CharField` | The recipient name retained on the parcel’s latest/final handover summary; individual handovers have their own rows. |
| [delivered_to_id_number](delivered_to_id_number.md) | `CharField` | The recipient identity number retained on the parcel’s handover summary. |
| [home_delivery_address](home_delivery_address.md) | `CharField` | The parcel’s scheduled home-delivery address. |
| [home_delivery_fee](home_delivery_fee.md) | `PositiveIntegerField` | The parcel-level accumulated/recorded home-delivery fee, distinct from the original freight price. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_parcel_number

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_parcel_number",
  "fields": [
    "company",
    "number"
  ],
  "definition": {
    "name": "uniq_parcel_number",
    "fields": [
      "company",
      "number"
    ]
  }
}
```


## Declared model methods

- [get_payment_mode_display()](../../../../apps/courier/models.py#L100).
- [__str__()](../../../../apps/courier/models.py#L104).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [courier.ParcelEvent.parcel](../ParcelEvent/parcel.md)
- [courier.ParcelHandover.parcel](../ParcelHandover/parcel.md)
- [treasury.Payment.parcel](../../treasury/Payment/parcel.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
