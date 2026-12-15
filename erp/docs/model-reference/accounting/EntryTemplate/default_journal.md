# accounting.EntryTemplate.default_journal

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this accounting.EntryTemplate record to its associated journal (accounting.Journal). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A reusable accounting-entry scheme, its editable/controlled behavior and required evidence.

## Definition

- Display label: **Journal par défaut**.
- Django type: `ForeignKey`.
- Model attribute: `default_journal`; stored value attribute: `default_journal_id`.
- Database column: `default_journal_id` in `accounting_entrytemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [accounting.Journal](../Journal/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L180).
- ORM reference: [get_or_create()](../../../../apps/accounting/seeds.py#L287).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
default_journal = models.ForeignKey(Journal, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                        verbose_name="Journal par défaut")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
