# courier.Baggage.owner_name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The baggage owner’s name recorded on the registration/label.

**Model context:** Baggage accompanying a trip/passenger, its collected price and withdrawal evidence.

## Definition

- Display label: **Voyageur**.
- Django type: `CharField`.
- Model attribute: `owner_name`; stored value attribute: `owner_name`.
- Database column: `owner_name` in `courier_baggage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **160** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=160, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L22).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
owner_name = models.CharField("Voyageur", max_length=160)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
