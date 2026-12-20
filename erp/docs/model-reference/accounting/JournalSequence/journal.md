# accounting.JournalSequence.journal

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The accounting journal used by this account/entry/import, including its manager, type and account-prefix controls.

**Model context:** The last validated voucher number for one journal/year, separate from entry identity.

## Definition

- Display label: **journal**.
- Django type: `ForeignKey`.
- Model attribute: `journal`; stored value attribute: `journal_id`.
- Database column: `journal_id` in `accounting_journalsequence`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [accounting.Journal](../Journal/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"sequences"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L161).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L142).
- ORM reference: [get_or_create()](../../../../apps/accounting/services.py#L148).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
journal = models.ForeignKey(Journal, on_delete=models.CASCADE, related_name="sequences")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
