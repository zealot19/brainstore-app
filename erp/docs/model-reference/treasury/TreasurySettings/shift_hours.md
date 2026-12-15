# treasury.TreasurySettings.shift_hours

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured normal cash-session duration in hours for the branch.

**Model context:** A branch’s shift length and whether partial parcel withdrawals are allowed.

## Definition

- Display label: **Durée de session (heures)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `shift_hours`; stored value attribute: `shift_hours`.
- Database column: `shift_hours` in `treasury_treasurysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `8`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L210).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
shift_hours = models.PositiveSmallIntegerField('Durée de session (heures)', default=8)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
