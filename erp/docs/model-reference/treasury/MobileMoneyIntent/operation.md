# treasury.MobileMoneyIntent.operation

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Single linked treasury receipt or expense created only after provider confirmation.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **operation**.
- Django type: `OneToOneField`.
- Model attribute: `operation`; stored value attribute: `operation_id`.
- Database column: `operation_id` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Operation](../Operation/README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"mobile_money_intent"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L307).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
operation=models.OneToOneField(Operation,null=True,blank=True,on_delete=models.PROTECT,related_name='mobile_money_intent')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
