# courier.Parcel.recipient_id_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The identity-document number recorded for the parcel recipient.

**Model context:** A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.

## Definition

- Display label: **CNI du destinataire**.
- Django type: `CharField`.
- Model attribute: `recipient_id_number`; stored value attribute: `recipient_id_number`.
- Database column: `recipient_id_number` in `courier_parcel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L69).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
recipient_id_number = models.CharField("CNI du destinataire", max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
