# transport.Settings.auto_sms

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Enables relevant automatic transport SMS generation; delivery still depends on gateway configuration, credit and dispatch results.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **SMS automatique au client**.
- Django type: `BooleanField`.
- Model attribute: `auto_sms`; stored value attribute: `auto_sms`.
- Database column: `auto_sms` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L68).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
auto_sms = models.BooleanField("SMS automatique au client", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
