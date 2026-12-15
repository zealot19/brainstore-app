# core.Currency.is_local

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks the company’s local currency; its effective rate is one rather than a fetched exchange-rate row.

**Model context:** A company currency and its local/display identity; dated exchange rates are kept separately.

## Definition

- Display label: **Devise locale**.
- Django type: `BooleanField`.
- Model attribute: `is_local`; stored value attribute: `is_local`.
- Database column: `is_local` in `core_currency`.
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

- [Declaration](../../../../apps/core/models.py#L148).
- Model behavior: [rate()](../../../../apps/core/models.py#L164).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L104).
- ORM reference: [filter()](../../../../apps/core/services/references.py#L18).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L45).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_local = models.BooleanField("Devise locale", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
