# hr.CareerMove.contract

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts.

**Model context:** A dated promotion/reclassification decision with new compensation/job values and a reversible previous-value snapshot.

## Definition

- Display label: **Personne**.
- Django type: `ForeignKey`.
- Model attribute: `contract`; stored value attribute: `contract_id`.
- Database column: `contract_id` in `hr_careermove`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Contract](../Contract/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"career_moves"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L736).
- ORM reference: [filter()](../../../../apps/hr/services.py#L418).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="career_moves", verbose_name="Personne")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
