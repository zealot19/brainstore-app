# audit.AuditEvent.object_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The identifier paired with an object type/screen/entity to find the referenced business record; it is not automatically an enforced cross-model foreign key.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **object id**.
- Django type: `CharField`.
- Model attribute: `object_id`; stored value attribute: `object_id`.
- Database column: `object_id` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L65).
- ORM reference: [__init__()](../../../../apps/audit/services.py#L80).
- ORM reference: [filter()](../../../../apps/audit/services.py#L106).
- ORM reference: [filter()](../../../../apps/hr/views.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
object_id = models.CharField(max_length=40, blank=True, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
