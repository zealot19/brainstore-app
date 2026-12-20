# treasury.MobileMoneyIntent.company

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **company**.
- Django type: `ForeignKey`.
- Model attribute: `company`; stored value attribute: `company_id`.
- Database column: `company_id` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Company](../../core/Company/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L294).
- ORM reference: [filter()](../../../../apps/plateforme/management/commands/reconcile_mobile_money.py#L18).
- ORM reference: [filter()](../../../../apps/plateforme/services/recovery.py#L37).
- ORM reference: [filter()](../../../../apps/treasury/momo.py#L53).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L59).
- ORM reference: [get()](../../../../apps/treasury/momo.py#L62).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L81).
- ORM reference: [select_related()](../../../../apps/treasury/momo.py#L112).
- ORM reference: [select_related()](../../../../apps/treasury/momo.py#L129).
- 2 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
company=models.ForeignKey('core.Company',on_delete=models.PROTECT,related_name='+')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
