# business.Operation.invalidate_reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The explanation required when undoing validation of this commercial operation.

**Model context:** A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements.

## Definition

- Display label: **invalidate reason**.
- Django type: `CharField`.
- Model attribute: `invalidate_reason`; stored value attribute: `invalidate_reason`.
- Database column: `invalidate_reason` in `business_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L677).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
invalidate_reason = models.CharField(max_length=200, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
