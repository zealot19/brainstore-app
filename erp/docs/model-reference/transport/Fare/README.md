# transport.Fare

A dated, currency-specific price for a route/station pair, fare class and one-way/return journey.

[Transvia / transport policy and references](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `transport_fare`.
- Source: [Declaration](../../../../apps/transport/models.py#L287).
- Default ordering: `["route__code", "to_station__code", "fare_class__code", "trip_type"]`.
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
| [route](route.md) | `ForeignKey` | Links this transport.Fare record to its associated route (transport.Route). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [from_station](from_station.md) | `ForeignKey` | Links this transport.Fare record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [to_station](to_station.md) | `ForeignKey` | Links this transport.Fare record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [fare_class](fare_class.md) | `ForeignKey` | Links this transport.Fare record to its associated fare class (transport.FareClass). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [trip_type](trip_type.md) | `CharField` | The fare/ticket classification as one-way or return journey. |
| [currency](currency.md) | `CharField` | The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history. |
| [price](price.md) | `PositiveIntegerField` | The price charged or offered by this item/rule. Model context determines whether it is a unit price, fixed fare or total fee. |
| [vat_rate](vat_rate.md) | `DecimalField` | The VAT percentage used when calculating this transaction’s tax snapshot; it is configuration, not proof of the legally applicable rate. |
| [transit_fee](transit_fee.md) | `PositiveIntegerField` | The extra transit fee added to the fare/charged price according to the ticket/fare flow. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |
| [valid_from](valid_from.md) | `DateField` | The beginning of the period in which this rate/rule/plan can be selected. |
| [valid_to](valid_to.md) | `DateField` | The last date of applicability for this rate/rule/plan; nullable values permit an open-ended configuration where the selector supports it. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/transport/models.py#L304).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [ticketing.Ticket.fare](../../ticketing/Ticket/fare.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
