# core.Currency.is_active

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this account/reference is enabled. Disabling it is different from deleting historical records.

**Model context:** A company currency and its local/display identity; dated exchange rates are kept separately.

## Definition

- Display label: **Active**.
- Django type: `BooleanField`.
- Model attribute: `is_active`; stored value attribute: `is_active`.
- Database column: `is_active` in `core_currency`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L149).
- ORM reference: [filter()](../../../../apps/transport/forms.py#L131).
- ORM reference: [filter()](../../../../apps/transport/services.py#L98).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_active = models.BooleanField("Active", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
