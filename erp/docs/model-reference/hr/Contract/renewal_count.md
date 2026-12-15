# hr.Contract.renewal_count

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The number of renewals already applied to this employment contract.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **renewal count**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `renewal_count`; stored value attribute: `renewal_count`.
- Database column: `renewal_count` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L579).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
renewal_count = models.PositiveSmallIntegerField(default=0, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
