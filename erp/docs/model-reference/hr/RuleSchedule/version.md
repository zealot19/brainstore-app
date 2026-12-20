# hr.RuleSchedule.version

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Immutable RuleVersion holding the exact source and parameters selected by this effective-date overlay.

**Model context:** Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.

## Definition

- Display label: **version**.
- Django type: `OneToOneField`.
- Model attribute: `version`; stored value attribute: `version_id`.
- Database column: `version_id` in `hr_ruleschedule`.
- Primary key: **False**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.RuleVersion](../RuleVersion/README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"schedule"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L826).
- ORM reference: [create()](../../../../apps/hr/rule_schedule.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
version=models.OneToOneField(RuleVersion,on_delete=models.PROTECT,related_name='schedule')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
