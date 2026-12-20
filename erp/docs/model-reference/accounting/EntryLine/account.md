# accounting.EntryLine.account

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The actual ledger Account posted by this entry line, subject to posting eligibility and journal/template restrictions.

**Model context:** One debit or credit posting to a ledger account inside an entry.

## Definition

- Display label: **account**.
- Django type: `ForeignKey`.
- Model attribute: `account`; stored value attribute: `account_id`.
- Database column: `account_id` in `accounting_entryline`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [accounting.Account](../Account/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"lines"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L327).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L207).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L560).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L672).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L700).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L830).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
account = models.ForeignKey(Account, on_delete=models.PROTECT, related_name="lines")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
