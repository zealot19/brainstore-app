# payroll.Payment.comments

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields.

**Model context:** An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

## Definition

- Display label: **Commentaires**.
- Django type: `TextField`.
- Model attribute: `comments`; stored value attribute: `comments`.
- Database column: `comments` in `payroll_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L214).
- ORM reference: [create()](../../../../apps/payroll/services.py#L310).
- ORM reference: [create()](../../../../apps/payroll/services.py#L333).
- ORM reference: [create()](../../../../apps/payroll/services.py#L359).
- ORM reference: [create()](../../../../apps/payroll/services.py#L376).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
comments = models.TextField("Commentaires", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
