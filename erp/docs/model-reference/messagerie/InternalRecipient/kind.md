# messagerie.InternalRecipient.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** One internal-message recipient’s delivery kind, read state and local deletion state.

## Definition

- Display label: **kind**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `messagerie_internalrecipient`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"TO"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **2** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=2, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L130).
- ORM reference: [create()](../../../../apps/messagerie/services/sending.py#L71).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField(max_length=2, default=TO)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
