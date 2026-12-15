# audit.AuditEvent.function

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded function/verb identifier identifying what happened in the audit event.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **Fonction**.
- Django type: `CharField`.
- Model attribute: `function`; stored value attribute: `function`.
- Database column: `function` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L58).
- Model behavior: [function_label()](../../../../apps/audit/models.py#L94).
- ORM reference: [__init__()](../../../../apps/audit/services.py#L80).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
function = models.CharField("Fonction", max_length=30)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
