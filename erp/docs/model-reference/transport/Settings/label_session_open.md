# transport.Settings.label_session_open

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The wording used to describe/open cash sessions in the configured transport workflow.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Libellé ouverture**.
- Django type: `CharField`.
- Model attribute: `label_session_open`; stored value attribute: `label_session_open`.
- Database column: `label_session_open` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"Ouverture de caisse"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **80** characters.

**Source comment:** Caisse

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L58).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
label_session_open = models.CharField("Libellé ouverture", max_length=80, default="Ouverture de caisse")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
