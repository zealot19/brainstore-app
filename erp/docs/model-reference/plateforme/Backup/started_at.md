# plateforme.Backup.started_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this processing run or operational journey actually began.

**Model context:** An instance-local module backup/archive with integrity, encryption and restoration metadata.

## Definition

- Display label: **Date**.
- Django type: `DateTimeField`.
- Model attribute: `started_at`; stored value attribute: `started_at`.
- Database column: `started_at` in `plateforme_backup`.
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

- [Declaration](../../../../apps/plateforme/models.py#L118).
- Model behavior: [__str__()](../../../../apps/plateforme/models.py#L133).
- ORM reference: [filter()](../../../../apps/plateforme/services/backups.py#L116).
- ORM reference: [filter()](../../../../apps/plateforme/services/modules.py#L245).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
started_at = models.DateTimeField("Date", default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
