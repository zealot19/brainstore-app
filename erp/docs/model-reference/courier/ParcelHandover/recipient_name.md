# courier.ParcelHandover.recipient_name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The parcel/handover recipient’s name preserved for release evidence.

**Model context:** One actual handover of some/all received pieces, including recipient identity and home-delivery fee.

## Definition

- Display label: **recipient name**.
- Django type: `CharField`.
- Model attribute: `recipient_name`; stored value attribute: `recipient_name`.
- Database column: `recipient_name` in `courier_parcelhandover`.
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

- [Declaration](../../../../apps/courier/models.py#L129).
- ORM reference: [create()](../../../../apps/courier/services.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
recipient_name = models.CharField(max_length=160)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
