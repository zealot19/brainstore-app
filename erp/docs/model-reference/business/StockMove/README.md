# business.StockMove

An append-only stock movement with before/after quantities, costing and reversal lineage.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_stockmove`.
- Source: [Declaration](../../../../apps/business/models.py#L361).
- Default ordering: `["-date", "-created_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [lot](lot.md) | `ForeignKey` | Links this business.StockMove record to its associated stock lot (business.StockLot). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [direction](direction.md) | `CharField` | The purchase/sale, inbound/outbound or synchronization direction selecting the owning workflow. Exact stored choices below define the valid directions. |
| [qty](qty.md) | `DecimalField` | The quantity of article/packaging units carried by this document or stock movement. |
| [unit_cost](unit_cost.md) | `DecimalField` | The cost assigned to one stock unit for valuation and margin calculations. |
| [unit_price](unit_price.md) | `DecimalField` | The agreed price for one unit on this transaction line/movement. |
| [margin](margin.md) | `BigIntegerField` | The stock movement’s recorded margin, derived from its relevant cost/price inputs. |
| [origin](origin.md) | `CharField` | The source classification of the backup or stock movement; exact codes below identify which workflow created it. |
| [document](document.md) | `ForeignKey` | Links this business.StockMove record to its associated document (business.Document). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [reference](reference.md) | `CharField` | The source voucher, receipt or external reference used to reconcile this record with supporting evidence. |
| [stock_before](stock_before.md) | `DecimalField` | The lot quantity captured immediately before this movement. |
| [stock_after](stock_after.md) | `DecimalField` | The lot quantity captured immediately after this movement. |
| [reason](reason.md) | `CharField` | The recorded business reason for this decision, movement or adjustment. |
| [reversal_of](reversal_of.md) | `OneToOneField` | The original entry/movement corrected by this inverse operation. Reversal preserves the original history instead of silently rewriting it. |
| [user](user.md) | `ForeignKey` | The user recorded as producing this stock movement. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

Additional model indexes:

```json
[
  {
    "name": "business_st_lot_id_7643ca_idx",
    "fields": [
      "lot",
      "date"
    ]
  },
  {
    "name": "business_st_documen_ce4474_idx",
    "fields": [
      "document"
    ]
  }
]
```

## Declared model methods

- [save()](../../../../apps/business/models.py#L386).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.StockMove.reversal_of](reversal_of.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
