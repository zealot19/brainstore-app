# audit.AuditTrigger.action

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The action/screen-control identifier being selected or recorded by the audit system.

**Model context:** A configured rule selecting which module/function actions are traced and how their audit label is rendered.

## Definition

- Display label: **Action (écran / contrôleur)**.
- Django type: `CharField`.
- Model attribute: `action`; stored value attribute: `action`.
- Database column: `action` in `audit_audittrigger`.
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

- [Declaration](../../../../apps/audit/models.py#L23).
- ORM reference: [filter()](../../../../apps/audit/screens.py#L59).
- ORM reference: [filter()](../../../../apps/audit/services.py#L56).
- ORM reference: [get_or_create()](../../../../apps/plateforme/services/modules.py#L211).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
action = models.CharField("Action (écran / contrôleur)", max_length=40)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
