# accounting.Entry.fiscal_year

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this accounting.Entry record to its associated fiscal year (accounting.FiscalYear). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **fiscal year**.
- Django type: `ForeignKey`.
- Model attribute: `fiscal_year`; stored value attribute: `fiscal_year_id`.
- Database column: `fiscal_year_id` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Relationship

- Target: [accounting.FiscalYear](../FiscalYear/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"entries"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L248).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L138).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L147).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L188).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L204).
- ORM reference: [create()](../../../../apps/accounting/services.py#L669).
- ORM reference: [create()](../../../../apps/accounting/services.py#L697).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L792).
- ORM reference: [create()](../../../../apps/accounting/services.py#L826).
- 4 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
fiscal_year = models.ForeignKey(FiscalYear, null=True, on_delete=models.PROTECT, related_name="entries", editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
