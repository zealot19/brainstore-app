# ticketing.LoyaltyMove.customer

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this ticketing.LoyaltyMove record to its associated customer (ticketing.Customer). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A signed points adjustment with its reason and optional originating ticket.

## Definition

- Display label: **customer**.
- Django type: `ForeignKey`.
- Model attribute: `customer`; stored value attribute: `customer_id`.
- Database column: `customer_id` in `ticketing_loyaltymove`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [ticketing.Customer](../Customer/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"moves"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L41).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L58).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="moves")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
