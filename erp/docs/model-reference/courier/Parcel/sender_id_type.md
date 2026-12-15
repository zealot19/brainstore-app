# courier.Parcel.sender_id_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The type of identity document supplied by the parcel sender.

**Model context:** A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.

## Definition

- Display label: **Type de pièce de l’expéditeur**.
- Django type: `CharField`.
- Model attribute: `sender_id_type`; stored value attribute: `sender_id_type`.
- Database column: `sender_id_type` in `courier_parcel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `""`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CNI | CNI |
| PASSPORT | Passeport |
| RESIDENCE | Carte de séjour |
| CNI_RECEIPT | Récépissé CNI |
| STUDENT | Carte d'élève |
| CHILD | Enfant |
| LOSS_CERT | Certificat de perte |
| NONE | Aucune pièce |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L65).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sender_id_type = models.CharField("Type de pièce de l’expéditeur", max_length=12, choices=ID_TYPES, blank=True, default="")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
