# business.PosCheckout.document

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The original completed sales invoice. A pending row is not committed independently of its sale transaction.

**Model context:** Instance-local durable checkout identity linking an unchanged cashier request to its original document/change without replaying sale effects. Excluded from replication and module restore.

## Definition

- Display label: **document**.
- Django type: `ForeignKey`.
- Model attribute: `document`; stored value attribute: `document_id`.
- Database column: `document_id` in `business_poscheckout`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.Document](../Document/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L766).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
document=models.ForeignKey('business.Document',null=True,on_delete=models.PROTECT,related_name='+')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
