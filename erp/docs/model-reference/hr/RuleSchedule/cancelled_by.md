# hr.RuleSchedule.cancelled_by

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this hr.RuleSchedule record to its associated Utilisateur (iam.User). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.

## Definition

- Display label: **cancelled by**.
- Django type: `ForeignKey`.
- Model attribute: `cancelled_by`; stored value attribute: `cancelled_by_id`.
- Database column: `cancelled_by_id` in `hr_ruleschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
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

- [Declaration](../../../../apps/hr/models.py#L836).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
cancelled_by=models.ForeignKey(dj_settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.PROTECT,related_name='+')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
