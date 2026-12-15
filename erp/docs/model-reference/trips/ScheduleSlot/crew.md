# trips.ScheduleSlot.crew

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The operational crew assigned to the plan/trip. CrewMember is a fleet record, separate from HR employment contracts.

**Model context:** A recurring, dated weekday/time plan from which individual trips can be generated.

## Definition

- Display label: **Personnels**.
- Django type: `ManyToManyField`.
- Model attribute: `crew`; stored value attribute: `crew`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [fleet.CrewMember](../../fleet/CrewMember/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `"_trips_scheduleslot_crew_+"` (`+` suppresses a reverse accessor).
- Intermediate model: [trips.ScheduleSlot_crew](../ScheduleSlot_crew/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L79).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
crew = models.ManyToManyField("fleet.CrewMember", blank=True, related_name="+", verbose_name="Personnels")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
