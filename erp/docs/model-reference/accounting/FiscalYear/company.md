# accounting.FiscalYear.company

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company.

**Model context:** An accounting exercise with dates, open/closed state and stored closing result/snapshot.

## Definition

- Display label: **Société**.
- Django type: `ForeignKey`.
- Model attribute: `company`; stored value attribute: `company_id`.
- Database column: `company_id` in `accounting_fiscalyear`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Company](../../core/Company/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models_base.py#L44).
- Declared on `core.BaseModel`; included here because the concrete model inherits/clones the field.
- Model behavior: [save()](../../../../apps/core/models_base.py#L62).
- ORM reference: [filter()](../../../../apps/accounting/forms.py#L59).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L98).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L118).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L444).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L455).
- ORM reference: [filter()](../../../../apps/accounting/seeds.py#L299).
- ORM reference: [create()](../../../../apps/accounting/seeds.py#L301).
- ORM reference: [filter()](../../../../apps/accounting/seeds.py#L303).
- 12 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
company = models.ForeignKey("core.Company", on_delete=models.PROTECT, related_name="+",
                                verbose_name="Société")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
