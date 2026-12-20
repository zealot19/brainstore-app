# business.ContractEvent.contract

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts.

**Model context:** A dated lifecycle event (for example suspension/restart/termination) for a recurring commercial contract.

## Definition

- Display label: **contract**.
- Django type: `ForeignKey`.
- Model attribute: `contract`; stored value attribute: `contract_id`.
- Database column: `contract_id` in `business_contractevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.Document](../Document/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"events"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L568).
- ORM reference: [create()](../../../../apps/business/documents.py#L423).
- ORM reference: [create()](../../../../apps/business/subscriptions.py#L103).
- ORM reference: [create()](../../../../apps/business/subscriptions.py#L125).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
contract = models.ForeignKey(Document, on_delete=models.CASCADE, related_name="events")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
