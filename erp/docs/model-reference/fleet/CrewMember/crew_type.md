# fleet.CrewMember.crew_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this fleet.CrewMember record to its associated crew type (fleet.CrewType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An operational crew member assigned to planned/actual trips; it is not the HR employee/contract record.

## Definition

- Display label: **Type de personnel**.
- Django type: `ForeignKey`.
- Model attribute: `crew_type`; stored value attribute: `crew_type_id`.
- Database column: `crew_type_id` in `fleet_crewmember`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [fleet.CrewType](../CrewType/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"members"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L197).
- Model behavior: [is_driver()](../../../../apps/fleet/models.py#L211).
- Model behavior: [save()](../../../../apps/fleet/models.py#L219).
- Model behavior: [__str__()](../../../../apps/fleet/models.py#L229).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
crew_type = models.ForeignKey(CrewType, verbose_name="Type de personnel", null=True, blank=True, on_delete=models.PROTECT, related_name="members")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
