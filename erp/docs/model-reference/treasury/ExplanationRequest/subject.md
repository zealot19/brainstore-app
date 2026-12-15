# treasury.ExplanationRequest.subject

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The short subject/heading of the message or explanation request.

**Model context:** A formal request to explain a cash discrepancy, with due time and response state.

## Definition

- Display label: **Objet**.
- Django type: `CharField`.
- Model attribute: `subject`; stored value attribute: `subject`.
- Database column: `subject` in `treasury_explanationrequest`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L121).
- ORM reference: [create()](../../../../apps/treasury/services.py#L222).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
subject = models.CharField("Objet", max_length=200)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
