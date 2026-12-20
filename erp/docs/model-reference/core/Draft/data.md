# core.Draft.data

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The unfinished form’s submitted field values, preserved so the same user can resume this screen. These are not yet a validated business record.

**Model context:** A user’s unfinished form data for a screen, separate from a saved business record.

## Definition

- Display label: **data**.
- Django type: `JSONField`.
- Model attribute: `data`; stored value attribute: `data`.
- Database column: `data` in `core_draft`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L252).
- ORM reference: [get_or_create()](../../../../apps/business/pos_recovery.py#L26).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
data = models.JSONField(default=dict)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
