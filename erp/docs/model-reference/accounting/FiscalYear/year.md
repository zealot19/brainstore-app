# accounting.FiscalYear.year

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The reference year used to select/group this exercise, period, numbering sequence or qualification.

**Model context:** An accounting exercise with dates, open/closed state and stored closing result/snapshot.

## Definition

- Display label: **Année**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `year`; stored value attribute: `year`.
- Database column: `year` in `accounting_fiscalyear`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1990, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=2100, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L71).
- Model behavior: [__str__()](../../../../apps/accounting/models.py#L87).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L444).
- ORM reference: [create()](../../../../apps/accounting/seeds.py#L301).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L167).
- ORM reference: [create()](../../../../apps/accounting/services.py#L802).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
year = models.PositiveSmallIntegerField("Année", validators=[MinValueValidator(1990), MaxValueValidator(2100)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
