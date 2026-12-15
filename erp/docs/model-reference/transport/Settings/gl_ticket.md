# transport.Settings.gl_ticket

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The ledger account number/prefix proposed for ticket revenue in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Recette billets**.
- Django type: `CharField`.
- Model attribute: `gl_ticket`; stored value attribute: `gl_ticket`.
- Database column: `gl_ticket` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"7061"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

**Source comment:** Comptes comptables

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L49).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
gl_ticket = models.CharField("Recette billets", max_length=20, default="7061")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
