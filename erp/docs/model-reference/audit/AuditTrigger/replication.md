# audit.AuditTrigger.replication

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured audit-trigger direction classification: none, send, receive or both. It is not the model synchronization registry itself.

**Model context:** A configured rule selecting which module/function actions are traced and how their audit label is rendered.

## Definition

- Display label: **Réplication**.
- Django type: `CharField`.
- Model attribute: `replication`; stored value attribute: `replication`.
- Database column: `replication` in `audit_audittrigger`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"NONE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| NONE | Non |
| SEND | Envoi |
| RECEIVE | Réception |
| BOTH | Envoi/Réception |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L29).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
replication = models.CharField("Réplication", max_length=8, choices=REPLICATION, default="NONE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
