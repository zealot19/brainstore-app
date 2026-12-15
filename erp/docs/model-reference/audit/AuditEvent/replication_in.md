# audit.AuditEvent.replication_in

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded inbound replication state (NONE or RECEIVED); this is a status code rather than a boolean flag.

**Model context:** An append-only application audit event with actor, object, request and optional diagnostic details.

## Definition

- Display label: **Réception**.
- Django type: `CharField`.
- Model attribute: `replication_in`; stored value attribute: `replication_in`.
- Database column: `replication_in` in `audit_auditevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"NONE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| NONE | — |
| RECEIVED | Reçu |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L65).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
replication_in = models.CharField("Réception", max_length=10, choices=IN, default="NONE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
