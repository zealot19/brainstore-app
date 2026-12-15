# audit.AuditEvent.queries

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Optional diagnostic query text retained by the audit workflow; it is not executed from this field.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **Requêtes**.
- Django type: `TextField`.
- Model attribute: `queries`; stored value attribute: `queries`.
- Database column: `queries` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L73).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
queries = models.TextField("Requêtes", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
