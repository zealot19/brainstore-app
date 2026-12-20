# hr.RuleVersion.rule

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this hr.RuleVersion record to its associated rule (hr.Rule). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A historical formula revision preserved for calculation traceability.

## Definition

- Display label: **rule**.
- Django type: `ForeignKey`.
- Model attribute: `rule`; stored value attribute: `rule_id`.
- Database column: `rule_id` in `hr_ruleversion`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Rule](../Rule/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"versions"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L297).
- ORM reference: [filter()](../../../../apps/hr/rule_schedule.py#L48).
- ORM reference: [create()](../../../../apps/hr/rule_schedule.py#L49).
- ORM reference: [create()](../../../../apps/hr/screens.py#L495).
- ORM reference: [create()](../../../../apps/hr/seeds.py#L156).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
rule = models.ForeignKey(Rule, on_delete=models.CASCADE, related_name="versions")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
