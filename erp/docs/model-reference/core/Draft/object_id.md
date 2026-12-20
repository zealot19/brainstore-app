# core.Draft.object_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The existing record being edited by the draft, if any; an empty value can represent a draft for a new record.

**Model context:** A user’s unfinished form data for a screen, separate from a saved business record.

## Definition

- Display label: **object id**.
- Django type: `UUIDField`.
- Model attribute: `object_id`; stored value attribute: `object_id`.
- Database column: `object_id` in `core_draft`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **32** characters.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L251).
- ORM reference: [get_or_create()](../../../../apps/business/pos_recovery.py#L26).
- ORM reference: [filter()](../../../../apps/business/pos_recovery.py#L51).
- ORM reference: [filter()](../../../../apps/business/subscriptions.py#L220).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
object_id = models.UUIDField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
