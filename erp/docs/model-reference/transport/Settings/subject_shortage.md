# transport.Settings.subject_shortage

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The subject proposed for an explanation request about a cash shortage.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Objet manquant**.
- Django type: `CharField`.
- Model attribute: `subject_shortage`; stored value attribute: `subject_shortage`.
- Database column: `subject_shortage` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"Manquant de caisse"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L65).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
subject_shortage = models.CharField("Objet manquant", max_length=120, default="Manquant de caisse")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
