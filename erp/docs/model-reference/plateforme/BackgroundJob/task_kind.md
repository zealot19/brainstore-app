# plateforme.BackgroundJob.task_kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The allow-listed background-job handler identifier; payload alone cannot choose arbitrary executable code.

**Model context:** A durable at-least-once work item with deduplication, retries and a worker lease.

## Definition

- Display label: **task kind**.
- Django type: `CharField`.
- Model attribute: `task_kind`; stored value attribute: `task_kind`.
- Database column: `task_kind` in `plateforme_backgroundjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| BACKUP | Sauvegarde |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L166).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
task_kind = models.CharField(max_length=20, choices=[('BACKUP', 'Sauvegarde')])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
