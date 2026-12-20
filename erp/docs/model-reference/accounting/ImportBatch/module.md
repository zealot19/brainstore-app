# accounting.ImportBatch.module

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The producer module identifier selected for accounting integration. Legacy import codes remain stored values even when display brands change.

**Model context:** A batch built from a producer module and date range, with duplicate fingerprint and validation report.

## Definition

- Display label: **Module**.
- Django type: `CharField`.
- Model attribute: `module`; stored value attribute: `module`.
- Database column: `module` in `accounting_importbatch`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| G_BOOKING | Transvia · Transport |
| G_HR | Talencia · RH & Paie |
| G_BUSINESS | Mercantis · Commerce & Stock |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L221).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L464).
- ORM reference: [create()](../../../../apps/accounting/imports.py#L522).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
module = models.CharField("Module", max_length=10, choices=MODULES)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
