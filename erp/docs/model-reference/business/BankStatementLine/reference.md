# business.BankStatementLine.reference

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The source voucher, receipt or external reference used to reconcile this record with supporting evidence.

**Model context:** One signed statement amount optionally matched to an existing treasury operation or collection.

## Definition

- Display label: **reference**.
- Django type: `CharField`.
- Model attribute: `reference`; stored value attribute: `reference`.
- Database column: `reference` in `business_bankstatementline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L741).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reference = models.CharField(max_length=120)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
