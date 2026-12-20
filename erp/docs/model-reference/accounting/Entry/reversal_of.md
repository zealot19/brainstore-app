# accounting.Entry.reversal_of

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The original entry/movement corrected by this inverse operation. Reversal preserves the original history instead of silently rewriting it.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **reversal of**.
- Django type: `OneToOneField`.
- Model attribute: `reversal_of`; stored value attribute: `reversal_of_id`.
- Database column: `reversal_of_id` in `accounting_entry`.
- Primary key: **False**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Relationship

- Target: [accounting.Entry](README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"reversal"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L262).
- Model behavior: [save()](../../../../apps/accounting/models.py#L295).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L629).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L630).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L619).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L665).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L691).
- ORM reference: [create()](../../../../apps/accounting/services.py#L697).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L750).
- ORM reference: [create()](../../../../apps/accounting/services.py#L826).
- 2 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reversal_of = models.OneToOneField("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="reversal",
                                       editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
