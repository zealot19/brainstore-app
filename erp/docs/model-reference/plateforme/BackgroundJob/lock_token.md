# plateforme.BackgroundJob.lock_token

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The worker-claim identity used to guard ownership of a background-job lease; it is not a user login token.

**Model context:** A durable at-least-once work item with deduplication, retries and a worker lease.

## Definition

- Display label: **lock token**.
- Django type: `UUIDField`.
- Model attribute: `lock_token`; stored value attribute: `lock_token`.
- Database column: `lock_token` in `plateforme_backgroundjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **32** characters.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L173).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L51).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L84).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L103).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
lock_token = models.UUIDField(null=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
