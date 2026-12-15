# messagerie.InternalRecipient.deleted_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data.

**Model context:** One internal-message recipient’s delivery kind, read state and local deletion state.

## Definition

- Display label: **deleted at**.
- Django type: `DateTimeField`.
- Model attribute: `deleted_at`; stored value attribute: `deleted_at`.
- Database column: `deleted_at` in `messagerie_internalrecipient`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L132).
- ORM reference: [filter()](../../../../apps/espace/views.py#L27).
- ORM reference: [filter()](../../../../apps/espace/views.py#L63).
- ORM reference: [filter()](../../../../apps/espace/views.py#L85).
- ORM reference: [filter()](../../../../apps/espace/views.py#L156).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
deleted_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
