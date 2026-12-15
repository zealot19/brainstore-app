# transport.LoyaltyRule.valid_from

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The beginning of the period in which this rate/rule/plan can be selected.

**Model context:** A dated points-earning/redemption rule selected by priority and effective date.

## Definition

- Display label: **Valide à partir du**.
- Django type: `DateField`.
- Model attribute: `valid_from`; stored value attribute: `valid_from`.
- Database column: `valid_from` in `transport_loyaltyrule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L309).
- Declared on `transport.DatedRule`; included here because the concrete model inherits/clones the field.
- Model behavior: [clean()](../../../../apps/transport/models.py#L315).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
valid_from = models.DateField("Valide à partir du", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
