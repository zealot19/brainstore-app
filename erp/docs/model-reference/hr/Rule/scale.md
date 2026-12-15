# hr.Rule.scale

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this hr.Rule record to its associated scale (hr.Scale). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A versioned restricted-language payroll calculation formula and its parameters.

## Definition

- Display label: **Barème**.
- Django type: `ForeignKey`.
- Model attribute: `scale`; stored value attribute: `scale_id`.
- Database column: `scale_id` in `hr_rule`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Scale](../Scale/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L281).
- ORM reference: [filter()](../../../../apps/hr/screens.py#L438).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L153).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
scale = models.ForeignKey(Scale, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                              verbose_name="Barème")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
