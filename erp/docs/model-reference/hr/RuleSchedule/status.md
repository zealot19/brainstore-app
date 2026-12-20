# hr.RuleSchedule.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

SCHEDULED participates in selection; CANCELLED retains evidence without selecting the version.

**Model context:** Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.

## Definition

- Display label: **status**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `hr_ruleschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"SCHEDULED"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| SCHEDULED | Programmée |
| CANCELLED | Annulée |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L831).
- ORM reference: [filter()](../../../../apps/hr/rule_schedule.py#L39).
- ORM reference: [filter()](../../../../apps/hr/rule_schedule.py#L65).
- ORM reference: [filter()](../../../../apps/hr/rule_schedule.py#L72).
- ORM reference: [filter()](../../../../apps/payroll/engine.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status=models.CharField(max_length=10,default='SCHEDULED',choices=[('SCHEDULED','Programmée'),('CANCELLED','Annulée')])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
