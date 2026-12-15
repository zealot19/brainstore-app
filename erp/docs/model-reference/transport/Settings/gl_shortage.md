# transport.Settings.gl_shortage

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The ledger account number/prefix proposed for cash shortages in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Manquant de caisse**.
- Django type: `CharField`.
- Model attribute: `gl_shortage`; stored value attribute: `gl_shortage`.
- Database column: `gl_shortage` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"6581"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L56).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
gl_shortage = models.CharField("Manquant de caisse", max_length=20, default="6581")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
