# plateforme.BackgroundJob.next_attempt_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The earliest time the worker should retry the queued background job.

**Model context:** A durable at-least-once work item with deduplication, retries and a worker lease.

## Definition

- Display label: **next attempt at**.
- Django type: `DateTimeField`.
- Model attribute: `next_attempt_at`; stored value attribute: `next_attempt_at`.
- Database column: `next_attempt_at` in `plateforme_backgroundjob`.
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

- [Declaration](../../../../apps/plateforme/models.py#L172).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L64).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L68).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
next_attempt_at = models.DateTimeField(default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
