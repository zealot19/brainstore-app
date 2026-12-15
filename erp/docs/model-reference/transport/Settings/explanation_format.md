# transport.Settings.explanation_format

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The cash explanation request numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Format n° demande d'explication**.
- Django type: `CharField`.
- Model attribute: `explanation_format`; stored value attribute: `explanation_format`.
- Database column: `explanation_format` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"DEM%n/%y"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L34).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
explanation_format = models.CharField("Format n° demande d'explication", max_length=30, default="DEM%n/%y")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
