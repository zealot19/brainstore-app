# business.BankStatementLine.operation

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

An existing shared treasury operation matched to this imported bank-evidence line; matching does not create the operation.

**Model context:** One signed statement amount optionally matched to an existing treasury operation or collection.

## Definition

- Display label: **operation**.
- Django type: `ForeignKey`.
- Model attribute: `operation`; stored value attribute: `operation_id`.
- Database column: `operation_id` in `business_bankstatementline`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Operation](../../treasury/Operation/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L742).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
operation = models.ForeignKey('treasury.Operation', null=True, blank=True, on_delete=models.PROTECT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
