# core.Branch.code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique.

**Model context:** A shared company branch/site used to scope users, operations and reports across modules.

## Definition

- Display label: **Sigle de l'agence**.
- Django type: `CharField`.
- Model attribute: `code`; stored value attribute: `code`.
- Database column: `code` in `core_branch`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L123).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L107).
- ORM reference: [filter()](../../../../apps/core/services/references.py#L58).
- ORM reference: [filter()](../../../../apps/iam/services/auth.py#L83).
- ORM reference: [filter()](../../../../apps/iam/services/auth.py#L115).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L48).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
code = models.CharField("Sigle de l'agence", max_length=12)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
