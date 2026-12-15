# payroll.PayRun.config_snapshot

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The calculation configuration/rules/base/item snapshot frozen for the run so later configuration changes can be distinguished from historical calculations.

**Model context:** One payroll simulation run, including filters, frozen settings/configuration and warnings/errors.

## Definition

- Display label: **config snapshot**.
- Django type: `JSONField`.
- Model attribute: `config_snapshot`; stored value attribute: `config_snapshot`.
- Database column: `config_snapshot` in `payroll_payrun`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L113).
- ORM reference: [create()](../../../../apps/payroll/services.py#L59).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
config_snapshot = models.JSONField(default=dict)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
