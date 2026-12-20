# business.PosCheckout

Instance-local durable checkout identity linking an unchanged cashier request to its original document/change without replaying sale effects. Excluded from replication and module restore.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_poscheckout`.
- Source: [Declaration](../../../../apps/business/models.py#L758).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [user](user.md) | `ForeignKey` | Links this business.PosCheckout record to its associated Utilisateur (iam.User). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [request_key](request_key.md) | `CharField` | Stable browser request reference retained across retries; unique within its company. |
| [request_hash](request_hash.md) | `CharField` | SHA-256 of the actor, desk, customer, normalized cart and payment/delivery details; changed input cannot reuse the reference. |
| [document](document.md) | `ForeignKey` | The original completed sales invoice. A pending row is not committed independently of its sale transaction. |
| [change](change.md) | `PositiveBigIntegerField` | The original cash change returned to the cashier, retained so a retry returns the same result. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_pos_checkout_key

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_pos_checkout_key",
  "fields": [
    "company",
    "request_key"
  ],
  "definition": {
    "name": "uniq_pos_checkout_key",
    "fields": [
      "company",
      "request_key"
    ]
  }
}
```


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
