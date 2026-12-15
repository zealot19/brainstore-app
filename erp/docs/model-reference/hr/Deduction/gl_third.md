# hr.Deduction.gl_third

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The third-party/payable ledger mapping used when exporting/importing this payroll item.

**Model context:** An employee withholding and/or employer contribution, calculated from a base, dependent item, scale or formula.

## Definition

- Display label: **Compte de tiers**.
- Django type: `CharField`.
- Model attribute: `gl_third`; stored value attribute: `gl_third`.
- Database column: `gl_third` in `hr_deduction`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L381).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L172).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
gl_third = models.CharField("Compte de tiers", max_length=12, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
