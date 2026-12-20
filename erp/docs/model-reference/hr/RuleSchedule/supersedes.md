# hr.RuleSchedule.supersedes

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Earlier open-ended schedule closed by this successor. Cancelling the latest future successor reopens that predecessor.

**Model context:** Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.

## Definition

- Display label: **supersedes**.
- Django type: `ForeignKey`.
- Model attribute: `supersedes`; stored value attribute: `supersedes_id`.
- Database column: `supersedes_id` in `hr_ruleschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.RuleSchedule](README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"successors"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L827).
- ORM reference: [create()](../../../../apps/hr/rule_schedule.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
supersedes=models.ForeignKey('self',null=True,blank=True,on_delete=models.PROTECT,related_name='successors')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
