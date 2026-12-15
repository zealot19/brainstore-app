# hr.HrSettings.sod_payroll_payment

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Separates payroll approval from disbursement approval: the user who validated a month’s payslips cannot validate their payroll payment when this control applies.

**Model context:** Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

## Definition

- Display label: **Séparation des tâches paie / paiement**.
- Django type: `BooleanField`.
- Model attribute: `sod_payroll_payment`; stored value attribute: `sod_payroll_payment`.
- Database column: `sod_payroll_payment` in `hr_hrsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** Celui qui a validé les bulletins d'un mois ne peut pas valider leur paiement.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L106).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sod_payroll_payment = models.BooleanField(
        "Séparation des tâches paie / paiement", default=True,
        help_text="Celui qui a validé les bulletins d'un mois ne peut pas valider leur paiement.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
