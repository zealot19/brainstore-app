# hr.CareerMove.previous_values

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The contract-field snapshot captured immediately before applying this dated HR decision. Invalidation uses it to restore the prior assignment/compensation where allowed.

**Model context:** A dated promotion/reclassification decision with new compensation/job values and a reversible previous-value snapshot.

## Definition

- Display label: **previous values**.
- Django type: `JSONField`.
- Model attribute: `previous_values`; stored value attribute: `previous_values`.
- Database column: `previous_values` in `hr_careermove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L751).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
previous_values = models.JSONField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
