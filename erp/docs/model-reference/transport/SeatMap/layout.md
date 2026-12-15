# transport.SeatMap.layout

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The normalized seating grid. Rows/cells encode numbered seats and non-seat cells such as aisle, driver and door; normalization renumbers usable seats in reading order.

**Model context:** A reusable physical seating-grid definition with a computed usable-seat count.

## Definition

- Display label: **Plan**.
- Django type: `JSONField`.
- Model attribute: `layout`; stored value attribute: `layout`.
- Database column: `layout` in `transport_seatmap`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** Rangées de cellules : n° de siège, _ allée, C chauffeur, P porte, . vide

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L144).
- Model behavior: [normalize()](../../../../apps/transport/models.py#L156).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
layout = models.JSONField("Plan", default=list, help_text="Rangées de cellules : n° de siège, _ allée, C chauffeur, P porte, . vide")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
