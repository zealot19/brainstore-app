# treasury.Payment

A transport collection-register row allocated to its ticket/baggage/parcel, cashier session and tender.

[Shared treasury (Transvia, Talencia and Mercantis)](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `treasury_payment`.
- Source: [Declaration](../../../../apps/treasury/models.py#L185).
- Default ordering: `["-at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [source](source.md) | `CharField` | The transport collection category (ticket, baggage, parcel or delivery), which selects the related source record and session aggregation category. |
| [ticket](ticket.md) | `ForeignKey` | Links this treasury.Payment record to its associated ticket (ticketing.Ticket). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [baggage](baggage.md) | `ForeignKey` | Links this treasury.Payment record to its associated baggage (courier.Baggage). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [parcel](parcel.md) | `ForeignKey` | Links this treasury.Payment record to its associated parcel (courier.Parcel). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [session](session.md) | `ForeignKey` | Links this treasury.Payment record to its associated cash session (treasury.CashSession). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [mode](mode.md) | `CharField` | The workflow mode selecting how the owning operation is processed. The exact stored codes and meanings are listed below. |
| [reference](reference.md) | `CharField` | The source voucher, receipt or external reference used to reconcile this record with supporting evidence. |
| [user](user.md) | `ForeignKey` | The user who recorded the transport collection event. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

Additional model indexes:

```json
[
  {
    "name": "treasury_pa_session_2a7b6c_idx",
    "fields": [
      "session",
      "source"
    ]
  }
]
```

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.BankStatementLine.payment](../../business/BankStatementLine/payment.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
