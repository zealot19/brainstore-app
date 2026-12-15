# courier.Parcel.weight_unit

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The unit in which shipment weight was entered; the service converts it to weight_kg.

**Model context:** A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.

## Definition

- Display label: **Unité**.
- Django type: `CharField`.
- Model attribute: `weight_unit`; stored value attribute: `weight_unit`.
- Database column: `weight_unit` in `courier_parcel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"kg"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **2** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| kg | kg |
| g | g |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=2, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
weight_unit = models.CharField("Unité", max_length=2, choices=[("kg", "kg"), ("g", "g")], default="kg")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
