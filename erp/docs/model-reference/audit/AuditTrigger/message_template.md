# audit.AuditTrigger.message_template

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The audit-trigger wording template used to build a trace label from available action values.

**Model context:** A configured rule selecting which module/function actions are traced and how their audit label is rendered.

## Definition

- Display label: **Modèle de message**.
- Django type: `TextField`.
- Model attribute: `message_template`; stored value attribute: `message_template`.
- Database column: `message_template` in `audit_audittrigger`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"{utilisateur} a exécuté {fonction} sur {action} #{id}"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L30).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
message_template = models.TextField("Modèle de message", blank=True,
                                        default="{utilisateur} a exécuté {fonction} sur {action} #{id}")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
