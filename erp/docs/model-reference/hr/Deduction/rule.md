# hr.Deduction.rule

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this hr.Deduction record to its associated rule (hr.Rule). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An employee withholding and/or employer contribution, calculated from a base, dependent item, scale or formula.

## Definition

- Display label: **Réglementation**.
- Django type: `ForeignKey`.
- Model attribute: `rule`; stored value attribute: `rule_id`.
- Database column: `rule_id` in `hr_deduction`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Rule](../Rule/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L376).
- ORM reference: [filter()](../../../../apps/hr/screens.py#L498).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L172).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
rule = models.ForeignKey(Rule, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Réglementation")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
