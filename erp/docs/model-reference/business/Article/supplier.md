# business.Article.supplier

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.Article record to its associated partner (business.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Fournisseur habituel**.
- Django type: `ForeignKey`.
- Model attribute: `supplier`; stored value attribute: `supplier_id`.
- Database column: `supplier_id` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.Partner](../Partner/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
supplier = models.ForeignKey(Partner, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                 verbose_name="Fournisseur habituel", limit_choices_to={"role": "SUPPLIER"})
```

---

[How the modules communicate](../../99-intermodule-communication.md)
