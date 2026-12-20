# accounting.Entry.template

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this accounting.Entry record to its associated entry template (accounting.EntryTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **Modèle**.
- Django type: `ForeignKey`.
- Model attribute: `template`; stored value attribute: `template_id`.
- Database column: `template_id` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [accounting.EntryTemplate](../EntryTemplate/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"entries"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L252).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L352).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L555).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
template = models.ForeignKey(EntryTemplate, null=True, blank=True, on_delete=models.SET_NULL, related_name="entries",
                                 verbose_name="Modèle")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
