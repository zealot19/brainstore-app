# transport.ParcelType.applies_to

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Restricts the category to baggage, parcels or both.

**Model context:** A parcel/baggage category with size limits, price bounds and usage restrictions.

## Definition

- Display label: **S'applique à**.
- Django type: `CharField`.
- Model attribute: `applies_to`; stored value attribute: `applies_to`.
- Database column: `applies_to` in `transport_parceltype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"ALL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| ALL | Tous |
| PARCEL | Colis |
| BAGGAGE | Bagage |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L198).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L62).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L184).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L243).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L314).
- ORM reference: [filter()](../../../../apps/transport/screens.py#L177).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
applies_to = models.CharField("S'applique à", max_length=8, choices=APPLIES, default=ALL)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
