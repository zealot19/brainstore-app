# hr.Deduction.beneficiary

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this hr.Deduction record to its associated partner (hr.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An employee withholding and/or employer contribution, calculated from a base, dependent item, scale or formula.

## Definition

- Display label: **Bénéficiaire**.
- Django type: `ForeignKey`.
- Model attribute: `beneficiary`; stored value attribute: `beneficiary_id`.
- Database column: `beneficiary_id` in `hr_deduction`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Partner](../Partner/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L368).
- ORM reference: [filter()](../../../../apps/hr/screens.py#L217).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L172).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L344).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
beneficiary = models.ForeignKey(Partner, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                    verbose_name="Bénéficiaire")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
