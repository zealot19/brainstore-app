# ticketing.Ticket

A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

[Transvia / passenger sales](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `ticketing_ticket`.
- Source: [Declaration](../../../../apps/ticketing/models.py#L54).
- Default ordering: `["-sold_at"]`.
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
| [expires_at](expires_at.md) | `DateTimeField` | The expiration timestamp after which this temporary token, hold, booking job or entitlement must no longer be treated as current. |
| [fare_currency](fare_currency.md) | `CharField` | The currency code of the fare selected when the ticket was sold. |
| [fare_exchange_rate](fare_exchange_rate.md) | `DecimalField` | The exchange-rate factor captured at ticket sale so later currency-rate changes do not silently reprice that ticket. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [trip](trip.md) | `ForeignKey` | Links this ticketing.Ticket record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [seat_number](seat_number.md) | `PositiveSmallIntegerField` | The numbered passenger seat assigned or temporarily held on a trip. |
| [customer](customer.md) | `ForeignKey` | The optional loyalty customer matched to this passenger sale; the ticket also preserves its own passenger identity snapshot. |
| [passenger_name](passenger_name.md) | `CharField` | The passenger name frozen on the ticket or online booking request. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [id_type](id_type.md) | `CharField` | The classification of the passenger/customer’s identity document, such as national ID or passport. |
| [id_number](id_number.md) | `CharField` | The identity-document number recorded for the person participating in this sale, crew record or handover. |
| [route](route.md) | `ForeignKey` | Links this ticketing.Ticket record to its associated route (transport.Route). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [from_station](from_station.md) | `ForeignKey` | Links this ticketing.Ticket record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [to_station](to_station.md) | `ForeignKey` | Links this ticketing.Ticket record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [fare_class](fare_class.md) | `ForeignKey` | Links this ticketing.Ticket record to its associated fare class (transport.FareClass). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [trip_type](trip_type.md) | `CharField` | The fare/ticket classification as one-way or return journey. |
| [is_return_leg](is_return_leg.md) | `BooleanField` | Identifies the ticket as the return segment of an outward/return pair. |
| [return_of](return_of.md) | `OneToOneField` | The outward ticket for this paired return ticket. A return leg may remain open without an assigned trip. |
| [fare](fare.md) | `ForeignKey` | Links this ticketing.Ticket record to its associated fare (transport.Fare). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [fare_amount](fare_amount.md) | `PositiveIntegerField` | The fare component of the ticket’s charged amount, separate from its transit fee. |
| [transit_fee](transit_fee.md) | `PositiveIntegerField` | The extra transit fee added to the fare/charged price according to the ticket/fare flow. |
| [amount](amount.md) | `PositiveIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [vat_rate](vat_rate.md) | `DecimalField` | The VAT percentage used when calculating this transaction’s tax snapshot; it is configuration, not proof of the legally applicable rate. |
| [paid_amount](paid_amount.md) | `PositiveIntegerField` | The amount already settled against this entitlement/document. The unpaid balance is derived from its total and applicable settlement rules. |
| [refunded_amount](refunded_amount.md) | `PositiveIntegerField` | The cumulative amount recorded as refunded on the passenger ticket. |
| [penalty_amount](penalty_amount.md) | `PositiveIntegerField` | The cancellation amount withheld from a passenger-ticket refund. |
| [payment_mode](payment_mode.md) | `CharField` | The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money. |
| [payment_ref](payment_ref.md) | `CharField` | The cashless/external payment reference recorded on the ticket for reconciliation. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [is_late](is_late.md) | `BooleanField` | Records the ticket’s late-passenger handling flag without changing the journey’s own lifecycle state. |
| [cancellation_reason](cancellation_reason.md) | `CharField` | The explanation retained when this journey/ticket is cancelled. |
| [points](points.md) | `PositiveSmallIntegerField` | The loyalty-point quantity attributed to this ticket, used when earning or reversing points on cancellation. |
| [sold_at](sold_at.md) | `DateTimeField` | When the passenger-ticket sale/registration was recorded. |
| [observation](observation.md) | `TextField` | A free-text operational observation preserved with the transaction. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_live_seat

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_live_seat",
  "fields": [
    "trip",
    "seat_number"
  ],
  "definition": {
    "name": "uniq_live_seat",
    "fields": [
      "trip",
      "seat_number"
    ],
    "condition": "(AND: ('is_deleted', False), ('status__in', ['RESERVED', 'PAID', 'BOARDED', 'NO_SHOW']), ('trip__isnull', False))"
  }
}
```

### uniq_ticket_number

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_ticket_number",
  "fields": [
    "company",
    "number"
  ],
  "definition": {
    "name": "uniq_ticket_number",
    "fields": [
      "company",
      "number"
    ]
  }
}
```


Additional model indexes:

```json
[
  {
    "name": "ticketing_t_trip_id_a6261b_idx",
    "fields": [
      "trip",
      "status"
    ]
  },
  {
    "name": "ticketing_t_phone_82ad82_idx",
    "fields": [
      "phone"
    ]
  }
]
```

## Declared model methods

- [get_payment_mode_display()](../../../../apps/ticketing/models.py#L55).
- [__str__()](../../../../apps/ticketing/models.py#L116).
- [balance_due()](../../../../apps/ticketing/models.py#L120).
- [is_open_return()](../../../../apps/ticketing/models.py#L124).

## Computed properties (not stored fields)

### balance_due

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/ticketing/models.py#L120)

```python
def balance_due(self):
        return max(0, self.amount - self.paid_amount)
```

### is_open_return

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/ticketing/models.py#L124)

```python
def is_open_return(self):
        return self.is_return_leg and self.trip_id is None
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [courier.Baggage.ticket](../../courier/Baggage/ticket.md)
- [ticketing.LoyaltyMove.ticket](../LoyaltyMove/ticket.md)
- [ticketing.Ticket.return_of](return_of.md)
- [treasury.Payment.ticket](../../treasury/Payment/ticket.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
