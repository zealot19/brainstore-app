# audit.AuditEvent.module_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **Module**.
- Django type: `CharField`.
- Model attribute: `module_code`; stored value attribute: `module_code`.
- Database column: `module_code` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L59).
- ORM reference: [__init__()](../../../../apps/audit/services.py#L80).
- ORM reference: [filter()](../../../../apps/dataio/portability.py#L125).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
module_code = models.CharField("Module", max_length=20, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
