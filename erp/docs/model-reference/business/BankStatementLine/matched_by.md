# business.BankStatementLine.matched_by

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user who reconciled this bank-evidence line to an existing financial movement.

**Model context:** One signed statement amount optionally matched to an existing treasury operation or collection.

## Definition

- Display label: **matched by**.
- Django type: `ForeignKey`.
- Model attribute: `matched_by`; stored value attribute: `matched_by_id`.
- Database column: `matched_by_id` in `business_bankstatementline`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L744).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
matched_by = models.ForeignKey('iam.User', null=True, blank=True, on_delete=models.PROTECT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
