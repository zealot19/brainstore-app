# hr.Scale.brackets

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

An ordered list of threshold rows using low, high, rate and index values. Scale calculation applies the configured progressive/flat logic; boundaries and continuity are checked in its editor/service.

**Model context:** A calculation scale containing ordered threshold/rate/index brackets.

## Definition

- Display label: **Plages**.
- Django type: `JSONField`.
- Model attribute: `brackets`; stored value attribute: `brackets`.
- Database column: `brackets` in `hr_scale`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** [{low, high, rate, fixed}] triées et continues

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L262).
- Model behavior: [mode()](../../../../apps/hr/models.py#L272).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L150).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
brackets = models.JSONField("Plages", default=list, help_text="[{low, high, rate, fixed}] triées et continues")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
