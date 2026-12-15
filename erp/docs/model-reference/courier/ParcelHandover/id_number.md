# courier.ParcelHandover.id_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The identity-document number recorded for the person participating in this sale, crew record or handover.

**Model context:** One actual handover of some/all received pieces, including recipient identity and home-delivery fee.

## Definition

- Display label: **id number**.
- Django type: `CharField`.
- Model attribute: `id_number`; stored value attribute: `id_number`.
- Database column: `id_number` in `courier_parcelhandover`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L130).
- ORM reference: [create()](../../../../apps/courier/services.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
id_number = models.CharField(max_length=40)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
