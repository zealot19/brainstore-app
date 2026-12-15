# hr.Contract.contract_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this hr.Contract record to its associated contract type (hr.ContractType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Type de contrat**.
- Django type: `ForeignKey`.
- Model attribute: `contract_type`; stored value attribute: `contract_type_id`.
- Database column: `contract_type_id` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.ContractType](../ContractType/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L555).
- Model behavior: [__str__()](../../../../apps/hr/models.py#L591).
- ORM reference: [filter()](../../../../apps/hr/screens.py#L233).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
contract_type = models.ForeignKey(ContractType, on_delete=models.PROTECT, related_name="+", verbose_name="Type de contrat")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
