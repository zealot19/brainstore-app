# hr.Grade.sort_order

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The order in which this reference or calculation line is presented/processed relative to its peers.

**Model context:** A personnel grade/rank and its display/report order.

## Definition

- Display label: **Ordre**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `sort_order`; stored value attribute: `sort_order`.
- Database column: `sort_order` in `hr_grade`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L192).
- ORM reference: [filter()](../../../../apps/hr/screens.py#L179).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L134).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sort_order = models.PositiveSmallIntegerField("Ordre", validators=[MinValueValidator(1)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
