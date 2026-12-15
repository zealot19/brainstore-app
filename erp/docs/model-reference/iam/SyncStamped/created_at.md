# iam.SyncStamped.created_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this record was created. Used to order events and trace when work entered the system.

**Model context:** Shared UUID and timestamps for synchronized permission/catalogue rows without their own company field.

## Definition

- Display label: **created at**.
- Django type: `DateTimeField`.
- Model attribute: `created_at`; stored value attribute: `created_at`.
- Database column: `created_at` in `iam_syncstamped`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Abstract base: this model has no standalone database table; concrete descendants receive these field definitions.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L21).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
created_at = models.DateTimeField(default=timezone.now, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
