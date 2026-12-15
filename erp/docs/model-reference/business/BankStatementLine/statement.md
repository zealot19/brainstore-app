# business.BankStatementLine.statement

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.BankStatementLine record to its associated bank statement (business.BankStatement). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** One signed statement amount optionally matched to an existing treasury operation or collection.

## Definition

- Display label: **statement**.
- Django type: `ForeignKey`.
- Model attribute: `statement`; stored value attribute: `statement_id`.
- Database column: `statement_id` in `business_bankstatementline`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.BankStatement](../BankStatement/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"lines"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L738).
- ORM reference: [__init__()](../../../../apps/business/reconciliation.py#L76).
- ORM reference: [filter()](../../../../apps/business/reconciliation.py#L105).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
statement = models.ForeignKey(BankStatement, on_delete=models.CASCADE, related_name='lines')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
