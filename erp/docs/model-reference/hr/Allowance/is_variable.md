# hr.Allowance.is_variable

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the earning item is eligible for monthly variable attribution.

**Model context:** An earning/benefit item with attribution, proration/tax and ledger-mapping rules.

## Definition

- Display label: **Variable**.
- Django type: `BooleanField`.
- Model attribute: `is_variable`; stored value attribute: `is_variable`.
- Database column: `is_variable` in `hr_allowance`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L325).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L160).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_variable = models.BooleanField("Variable", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
