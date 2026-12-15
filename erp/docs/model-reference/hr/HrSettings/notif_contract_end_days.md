# hr.HrSettings.notif_contract_end_days

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured warning lead time in days for contract-end alerts.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Fin de contrat (jours)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `notif_contract_end_days`; stored value attribute: `notif_contract_end_days`.
- Database column: `notif_contract_end_days` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `30`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source comment:** Notifications

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L92).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
notif_contract_end_days = models.PositiveSmallIntegerField("Fin de contrat (jours)", default=30)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
