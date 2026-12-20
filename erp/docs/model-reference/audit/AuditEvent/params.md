# audit.AuditEvent.params

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Structured request/action parameters captured for traceability. Sensitive-value redaction is handled by the audit service, not by JSONField itself.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **Paramètres**.
- Django type: `JSONField`.
- Model attribute: `params`; stored value attribute: `params`.
- Database column: `params` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L74).
- ORM reference: [__init__()](../../../../apps/audit/services.py#L80).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
params = models.JSONField("Paramètres", default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
