# core.ExchangeRate.source

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the dated rate was entered manually or obtained through the configured BEAC source.

**Model context:** A dated currency conversion rate. Currency.rate selects the latest eligible rate rather than overwriting rate history.

## Definition

- Display label: **source**.
- Django type: `CharField`.
- Model attribute: `source`; stored value attribute: `source`.
- Database column: `source` in `core_exchangerate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MANUAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MANUAL | Saisie |
| BEAC | BEAC |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L178).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source = models.CharField(max_length=20, default=MANUAL, choices=[(MANUAL, "Saisie"), (BEAC, "BEAC")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
