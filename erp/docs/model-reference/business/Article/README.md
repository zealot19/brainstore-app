# business.Article

A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_article`.
- Source: [Declaration](../../../../apps/business/models.py#L216).
- Default ordering: `["ref"]`.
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
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [family](family.md) | `ForeignKey` | Links this business.Article record to its associated family (business.Family). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [unit](unit.md) | `ForeignKey` | Links this business.Article record to its associated unit (business.Unit). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [ref](ref.md) | `CharField` | The catalogue/business reference used to identify this item in transactions. |
| [replacement_ref](replacement_ref.md) | `CharField` | The replacement/substitute reference shown for an article. |
| [symbol](symbol.md) | `CharField` | A compact display symbol for a currency/article, separate from its stable code/reference. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [dimensions](dimensions.md) | `CharField` | The catalogue item’s descriptive dimensions used in identification and logistics. |
| [weight](weight.md) | `DecimalField` | The originally entered shipment weight before normalization to kilograms. |
| [manufacturer](manufacturer.md) | `CharField` | The product/packaging manufacturer’s descriptive name. |
| [supplier](supplier.md) | `ForeignKey` | Links this business.Article record to its associated partner (business.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [warranty_months](warranty_months.md) | `PositiveSmallIntegerField` | The article’s descriptive warranty duration in months. |
| [purchase_price](purchase_price.md) | `DecimalField` | The article’s reference purchase/unit-cost price used as a proposed input in commercial transactions. |
| [sale_price](sale_price.md) | `DecimalField` | The article’s proposed unit selling price before applicable quantity prices/promotions/document adjustments. |
| [min_price](min_price.md) | `DecimalField` | The lower permitted selling-price bound for the article or parcel/baggage category. |
| [max_price](max_price.md) | `DecimalField` | The configured upper price bound for this article or parcel/baggage category. |
| [promotion](promotion.md) | `ForeignKey` | Links this business.Article record to its associated promotion (business.Promotion). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [alert_qty](alert_qty.md) | `DecimalField` | The stock quantity threshold used to flag low stock. |
| [expires](expires.md) | `BooleanField` | Whether expiry/shelf-life tracking applies to this article’s stock lots. |
| [shelf_life_months](shelf_life_months.md) | `PositiveSmallIntegerField` | The storage-life duration in months used when expiry tracking is enabled. |
| [recurring](recurring.md) | `BooleanField` | Whether this article/service can participate in recurring subscription billing. |
| [period](period.md) | `CharField` | The recurrence unit for subscription-capable catalogue items (day/week/month/year), not a payroll YYYY-MM key. |
| [period_count](period_count.md) | `PositiveSmallIntegerField` | The number of period units making up a recurring billing interval. |
| [prorata](prorata.md) | `BooleanField` | Whether this earning/subscription is adjusted proportionally for the relevant part-period, as implemented by its calculation workflow. |
| [excise_liable](excise_liable.md) | `BooleanField` | Whether the article participates in configured excise-duty calculations. |
| [account_stock](account_stock.md) | `CharField` | The ledger account mapping used for this catalogue item’s stock value in accounting integration. |
| [account_variation](account_variation.md) | `CharField` | The ledger account mapping used for this article’s inventory-value change/stock movement counterpart. |
| [account_sale](account_sale.md) | `CharField` | The ledger account mapping used for revenue from this article during sales imports. |
| [account_purchase](account_purchase.md) | `CharField` | The ledger account mapping used for purchases/expenses for this article. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |
| [is_system](is_system.md) | `BooleanField` | Marks a seeded or application-owned reference that normal management flows may protect from deletion or alteration. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_biz_article

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_biz_article",
  "fields": [
    "company",
    "ref"
  ],
  "definition": {
    "name": "uniq_biz_article",
    "fields": [
      "company",
      "ref"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/business/models.py#L259).
- [stocked()](../../../../apps/business/models.py#L263).

## Computed properties (not stored fields)

### stocked

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/business/models.py#L263)

```python
def stocked(self):
        return self.kind != self.SERVICE
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.DocumentLine.article](../DocumentLine/article.md)
- [business.PriceRange.article](../PriceRange/article.md)
- [business.StockLot.article](../StockLot/article.md)
- [business.Transformation.from_article](../Transformation/from_article.md)
- [business.Transformation.to_article](../Transformation/to_article.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
