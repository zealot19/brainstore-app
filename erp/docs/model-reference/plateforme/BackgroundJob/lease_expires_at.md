# plateforme.BackgroundJob.lease_expires_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When a worker’s temporary claim on the job expires so abandoned work can be retried.

**Model context:** A durable at-least-once work item with deduplication, retries and a worker lease.

## Definition

- Display label: **lease expires at**.
- Django type: `DateTimeField`.
- Model attribute: `lease_expires_at`; stored value attribute: `lease_expires_at`.
- Database column: `lease_expires_at` in `plateforme_backgroundjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L174).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L49).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L51).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L84).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L103).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
lease_expires_at = models.DateTimeField(null=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
