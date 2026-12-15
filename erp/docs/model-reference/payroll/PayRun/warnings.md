# payroll.PayRun.warnings

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A list of non-fatal calculation/contract findings raised by the run. DONE does not mean this list is empty or that payroll has been approved.

**Model context:** One payroll simulation run, including filters, frozen settings/configuration and warnings/errors.

## Definition

- Display label: **warnings**.
- Django type: `JSONField`.
- Model attribute: `warnings`; stored value attribute: `warnings`.
- Database column: `warnings` in `payroll_payrun`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L117).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
warnings = models.JSONField(default=list)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
