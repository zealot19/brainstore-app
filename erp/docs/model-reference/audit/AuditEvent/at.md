# audit.AuditEvent.at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this event, action or snapshot was recorded.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **at**.
- Django type: `DateTimeField`.
- Model attribute: `at`; stored value attribute: `at`.
- Database column: `at` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L54).
- ORM reference: [filter()](../../../../apps/plateforme/services/dashboard.py#L26).
- ORM reference: [filter()](../../../../apps/plateforme/services/dashboard.py#L29).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
at = models.DateTimeField(default=timezone.now, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
