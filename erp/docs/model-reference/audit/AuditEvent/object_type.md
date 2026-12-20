# audit.AuditEvent.object_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The application/model discriminator used with object_id to identify the affected/attached record across modules.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **object type**.
- Django type: `CharField`.
- Model attribute: `object_type`; stored value attribute: `object_type`.
- Database column: `object_type` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L64).
- ORM reference: [__init__()](../../../../apps/audit/services.py#L80).
- ORM reference: [filter()](../../../../apps/audit/services.py#L106).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
object_type = models.CharField(max_length=60, blank=True, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
