# audit.AuditEvent.action

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The action/screen-control identifier being selected or recorded by the audit system.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **Action**.
- Django type: `CharField`.
- Model attribute: `action`; stored value attribute: `action`.
- Database column: `action` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L60).
- ORM reference: [__init__()](../../../../apps/audit/services.py#L80).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
action = models.CharField("Action", max_length=40)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
