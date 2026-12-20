# treasury.MobileMoneyIntent.created_by

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user recorded as the creator. BaseModel fills it from the current request context when available.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **created by**.
- Django type: `ForeignKey`.
- Model attribute: `created_by`; stored value attribute: `created_by_id`.
- Database column: `created_by_id` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L310).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L59).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L81).
- ORM reference: [select_related()](../../../../apps/treasury/momo.py#L129).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
created_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='+')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
