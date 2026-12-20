# accounting.Entry.correction_of

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this accounting.Entry record to its associated entry (accounting.Entry). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **correction of**.
- Django type: `ForeignKey`.
- Model attribute: `correction_of`; stored value attribute: `correction_of_id`.
- Database column: `correction_of_id` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Relationship

- Target: [accounting.Entry](README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"corrections"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L264).
- Model behavior: [save()](../../../../apps/accounting/models.py#L295).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L631).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L661).
- ORM reference: [create()](../../../../apps/accounting/services.py#L669).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
correction_of = models.ForeignKey('self',null=True,blank=True,on_delete=models.PROTECT,related_name='corrections',editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
