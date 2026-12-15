# hr.Contract.extra_deductions

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The additional deduction configurations specifically assigned to this employment contract.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Retenues souscrites**.
- Django type: `ManyToManyField`.
- Model attribute: `extra_deductions`; stored value attribute: `extra_deductions`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

**Source help text:** Retenues à attribution manuelle (mutuelle…).

## Relationship

- Target: [hr.Deduction](../Deduction/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `"_hr_contract_extra_deductions_+"` (`+` suppresses a reverse accessor).
- Intermediate model: [hr.Contract_extra_deductions](../Contract_extra_deductions/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L582).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
extra_deductions = models.ManyToManyField(Deduction, blank=True, related_name="+", verbose_name="Retenues souscrites",
                                              help_text="Retenues à attribution manuelle (mutuelle…).",
                                              limit_choices_to={"attribution": "MANUAL"})
```

---

[How the modules communicate](../../99-intermodule-communication.md)
