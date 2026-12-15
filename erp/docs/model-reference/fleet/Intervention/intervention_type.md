# fleet.Intervention.intervention_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this fleet.Intervention record to its associated intervention type (fleet.InterventionType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A dated vehicle service/contract intervention, its mileage and cost.

## Definition

- Display label: **Type d'intervention**.
- Django type: `ForeignKey`.
- Model attribute: `intervention_type`; stored value attribute: `intervention_type_id`.
- Database column: `intervention_type_id` in `fleet_intervention`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [fleet.InterventionType](../InterventionType/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/catalog_models.py#L125).
- Model behavior: [__str__()](../../../../apps/fleet/catalog_models.py#L140).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
intervention_type = models.ForeignKey(InterventionType, verbose_name="Type d'intervention", on_delete=models.PROTECT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
