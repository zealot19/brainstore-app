# business.BankStatementLine.matched_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When the statement line was matched to an existing financial movement.

**Model context:** One signed statement amount optionally matched to an existing treasury operation or collection.

## Definition

- Display label: **matched at**.
- Django type: `DateTimeField`.
- Model attribute: `matched_at`; stored value attribute: `matched_at`.
- Database column: `matched_at` in `business_bankstatementline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L745).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
matched_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
