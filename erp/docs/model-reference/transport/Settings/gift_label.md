# transport.Settings.gift_label

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The description of the loyalty reward offered when points are redeemed.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Cadeau offert**.
- Django type: `CharField`.
- Model attribute: `gift_label`; stored value attribute: `gift_label`.
- Database column: `gift_label` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"Billet aller simple offert"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L41).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
gift_label = models.CharField("Cadeau offert", max_length=120, default="Billet aller simple offert")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
