# hr.LeaveRequest.end_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The ending date of this record’s effective/event interval. Blank/null has the meaning defined by the owning workflow, rather than automatically meaning today.

**Model context:** A requested/approved employee leave period and any associated allowance payout details.

## Definition

- Display label: **Date fin**.
- Django type: `DateField`.
- Model attribute: `end_date`; stored value attribute: `end_date`.
- Database column: `end_date` in `hr_leaverequest`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L688).
- ORM reference: [__init__()](../../../../apps/espace/views.py#L381).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
end_date = models.DateField("Date fin")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
