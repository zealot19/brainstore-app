# payroll.Payment.person

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account.

**Model context:** An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

## Definition

- Display label: **Personnel**.
- Django type: `ForeignKey`.
- Model attribute: `person`; stored value attribute: `person_id`.
- Database column: `person_id` in `payroll_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Person](../../hr/Person/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L206).
- Model behavior: [beneficiary_name()](../../../../apps/payroll/models.py#L231).
- ORM reference: [create()](../../../../apps/payroll/services.py#L310).
- ORM reference: [create()](../../../../apps/payroll/services.py#L333).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
person = models.ForeignKey("hr.Person", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                               verbose_name="Personnel")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
