# treasury.Operation.type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this treasury.Operation record to its associated operation type (transport.OperationType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **Opération**.
- Django type: `ForeignKey`.
- Model attribute: `type`; stored value attribute: `type_id`.
- Database column: `type_id` in `treasury_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [transport.OperationType](../../transport/OperationType/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L151).
- ORM reference: [create()](../../../../apps/treasury/services.py#L178).
- ORM reference: [create()](../../../../apps/treasury/services.py#L302).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
type = models.ForeignKey("transport.OperationType", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Opération")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
