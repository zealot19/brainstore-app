# hr.RuleVersion.params

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The named formula-parameter configuration parsed by the HR rule engine; supported syntax and values are defined by parse_params and the formula editor.

**Model context:** A historical formula revision preserved for calculation traceability.

## Definition

- Display label: **params**.
- Django type: `CharField`.
- Model attribute: `params`; stored value attribute: `params`.
- Database column: `params` in `hr_ruleversion`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L300).
- ORM reference: [create()](../../../../apps/hr/rule_schedule.py#L49).
- ORM reference: [create()](../../../../apps/hr/screens.py#L495).
- ORM reference: [create()](../../../../apps/hr/seeds.py#L156).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
params = models.CharField(max_length=200, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
