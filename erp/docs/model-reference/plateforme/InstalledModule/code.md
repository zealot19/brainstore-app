# plateforme.InstalledModule.code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique.

**Model context:** The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.

## Definition

- Display label: **Code**.
- Django type: `CharField`.
- Model attribute: `code`; stored value attribute: `code`.
- Database column: `code` in `plateforme_installedmodule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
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

- [Declaration](../../../../apps/plateforme/models.py#L23).
- Model behavior: [display_name()](../../../../apps/plateforme/models.py#L50).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L83).
- ORM reference: [get_or_create()](../../../../apps/accounting/management/commands/enable_accounting.py#L25).
- ORM reference: [get_or_create()](../../../../apps/business/management/commands/enable_business.py#L24).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L111).
- ORM reference: [filter()](../../../../apps/core/services/references.py#L41).
- ORM reference: [filter()](../../../../apps/documents/services.py#L241).
- ORM reference: [filter()](../../../../apps/espace/views.py#L43).
- ORM reference: [get_or_create()](../../../../apps/hr/management/commands/enable_hr.py#L25).
- 11 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
code = models.CharField("Code", max_length=20)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
