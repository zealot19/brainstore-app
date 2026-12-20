# core.Company.code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique.

**Model context:** A tenant company. It is the root used to separate one company’s records from another’s.

## Definition

- Display label: **Code**.
- Django type: `CharField`.
- Model attribute: `code`; stored value attribute: `code`.
- Database column: `code` in `core_company`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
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

- [Declaration](../../../../apps/core/models.py#L25).
- Model behavior: [__str__()](../../../../apps/core/models.py#L33).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L100).
- ORM reference: [filter()](../../../../apps/plateforme/institution_forms.py#L84).
- ORM reference: [filter()](../../../../apps/plateforme/management/commands/reconcile_mobile_money.py#L16).
- ORM reference: [filter()](../../../../apps/plateforme/management/commands/recovery_inventory.py#L14).
- ORM reference: [filter()](../../../../apps/plateforme/management/commands/recovery_status.py#L12).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L30).
- ORM reference: [filter()](../../../../apps/sync/management/commands/bootstrap_from_master.py#L9).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
code = models.CharField("Code", max_length=20, unique=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
