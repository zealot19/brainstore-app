# business.Partner.sales_rep

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.Partner record to its associated sales rep (business.SalesRep). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

## Definition

- Display label: **Commercial**.
- Django type: `ForeignKey`.
- Model attribute: `sales_rep`; stored value attribute: `sales_rep_id`.
- Database column: `sales_rep_id` in `business_partner`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.SalesRep](../SalesRep/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"customers"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L145).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sales_rep = models.ForeignKey(SalesRep, null=True, blank=True, on_delete=models.SET_NULL, related_name="customers",
                                  verbose_name="Commercial")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
