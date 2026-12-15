# sync.OnlineBookingJob

A master-to-agency job relaying an online booking request; its result is separate from ordinary model replication.

[Shared instance synchronization](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sync_onlinebookingjob`.
- Source: [Declaration](../../../../apps/sync/models.py#L75).
- Default ordering: `["created_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [trip_id](trip_id.md) | `UUIDField` | The remote trip identifier carried by an online booking job; it is a UUID payload reference, not a local Trip foreign key. |
| [agency](agency.md) | `ForeignKey` | Links this sync.OnlineBookingJob record to its associated Agence (core.Branch). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [passenger_name](passenger_name.md) | `CharField` | The passenger name frozen on the ticket or online booking request. |
| [passenger_phone](passenger_phone.md) | `CharField` | The booking requester/passenger’s contact telephone number. |
| [passenger_email](passenger_email.md) | `EmailField` | The booking requester/passenger’s contact email address. |
| [payment_method](payment_method.md) | `CharField` | The online booking request’s selected payment method; the relay job does not itself establish that payment succeeded. |
| [payment_phone](payment_phone.md) | `CharField` | The payment-related telephone number supplied with the online booking request. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [result](result.md) | `JSONField` | The structured result returned by the agency booking relay, such as the created ticket/reference or rejection details. DONE does not by itself prove external payment settlement. |
| [error](error.md) | `CharField` | The error text recorded by the last failed processing attempt; it is diagnostic state, not a successful business result. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [expires_at](expires_at.md) | `DateTimeField` | The expiration timestamp after which this temporary token, hold, booking job or entitlement must no longer be treated as current. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [save()](../../../../apps/sync/models.py#L97).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
