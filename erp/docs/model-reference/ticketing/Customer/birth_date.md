# ticketing.Customer.birth_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The person’s date of birth used for identity and age-related context.

**Model context:** A transport loyalty customer, with identity/contact details and accumulated points.

## Definition

- Display label: **Date de naissance**.
- Django type: `DateField`.
- Model attribute: `birth_date`; stored value attribute: `birth_date`.
- Database column: `birth_date` in `ticketing_customer`.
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

- [Declaration](../../../../apps/ticketing/models.py#L22).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
birth_date = models.DateField("Date de naissance", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
