# sms.SmsList.period_field

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Selects which date of the population source is used by a dynamic SMS list’s date filters.

**Model context:** A dynamic or manually entered recipient list and its population filters.

## Definition

- Display label: **Période**.
- Django type: `CharField`.
- Model attribute: `period_field`; stored value attribute: `period_field`.
- Database column: `period_field` in `sms_smslist`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"NONE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| NONE | Aucune |
| CREATED | Date de création |
| DEPARTURE | Date de départ |
| ARRIVAL | Date d'arrivée |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L75).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
period_field = models.CharField("Période", max_length=10, choices=PERIODS, default="NONE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
