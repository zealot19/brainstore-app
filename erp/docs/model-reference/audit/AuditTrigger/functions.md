# audit.AuditTrigger.functions

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A list of action-verb codes such as create, edit or valid for which this module/action trigger should emit audit records.

**Model context:** A configured rule selecting which module/function actions are traced and how their audit label is rendered.

## Definition

- Display label: **Fonctions tracées**.
- Django type: `JSONField`.
- Model attribute: `functions`; stored value attribute: `functions`.
- Database column: `functions` in `audit_audittrigger`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/audit/models.py#L24).
- ORM reference: [get_or_create()](../../../../apps/plateforme/services/modules.py#L211).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
functions = models.JSONField("Fonctions tracées", default=list)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
