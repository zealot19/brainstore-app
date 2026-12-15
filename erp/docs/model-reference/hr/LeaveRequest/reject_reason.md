# hr.LeaveRequest.reject_reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The explanation retained when an employee leave request is rejected.

**Model context:** A requested/approved employee leave period and any associated allowance payout details.

## Definition

- Display label: **reject reason**.
- Django type: `TextField`.
- Model attribute: `reject_reason`; stored value attribute: `reject_reason`.
- Database column: `reject_reason` in `hr_leaverequest`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L692).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reject_reason = models.TextField(blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
