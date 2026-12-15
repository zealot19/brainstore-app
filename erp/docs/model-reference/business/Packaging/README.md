# business.Packaging

A stocked/depositable packaging reference distinct from the goods it accompanies.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_packaging`.
- Source: [Declaration](../../../../apps/business/models.py#L280).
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
| [family](family.md) | `ForeignKey` | Links this business.Packaging record to its associated family (business.Family). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [ref](ref.md) | `CharField` | The catalogue/business reference used to identify this item in transactions. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [unit](unit.md) | `ForeignKey` | Links this business.Packaging record to its associated unit (business.Unit). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [deposit_price](deposit_price.md) | `DecimalField` | The deposit amount charged for one unit of returnable packaging. |
| [alert_qty](alert_qty.md) | `DecimalField` | The stock quantity threshold used to flag low stock. |
| [manufacturer](manufacturer.md) | `CharField` | The product/packaging manufacturer’s descriptive name. |
| [account_stock](account_stock.md) | `CharField` | The ledger account mapping used for this catalogue item’s stock value in accounting integration. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_biz_packaging

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_biz_packaging",
  "fields": [
    "company",
    "ref"
  ],
  "definition": {
    "name": "uniq_biz_packaging",
    "fields": [
      "company",
      "ref"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/business/models.py#L297).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.DocumentLine.packaging](../DocumentLine/packaging.md)
- [business.StockLot.packaging](../StockLot/packaging.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
