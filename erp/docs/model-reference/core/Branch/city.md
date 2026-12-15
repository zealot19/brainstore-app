# core.Branch.city

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The city associated with this company/person/site; it supplies location and printed address information.

**Model context:** A shared company branch/site used to scope users, operations and reports across modules.

## Definition

- Display label: **Ville**.
- Django type: `CharField`.
- Model attribute: `city`; stored value attribute: `city`.
- Database column: `city` in `core_branch`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L126).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L107).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L48).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
city = models.CharField("Ville", max_length=60)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
