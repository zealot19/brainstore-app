# core.Draft.updated_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling.

**Model context:** A user’s unfinished form data for a screen, separate from a saved business record.

## Definition

- Display label: **updated at**.
- Django type: `DateTimeField`.
- Model attribute: `updated_at`; stored value attribute: `updated_at`.
- Database column: `updated_at` in `core_draft`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L253).
- ORM reference: [filter()](../../../../apps/plateforme/services/maintenance.py#L41).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
updated_at = models.DateTimeField(default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
