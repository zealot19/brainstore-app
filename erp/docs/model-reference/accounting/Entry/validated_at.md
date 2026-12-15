# accounting.Entry.validated_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this record was approved/validated by its business workflow.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **validated at**.
- Django type: `DateTimeField`.
- Model attribute: `validated_at`; stored value attribute: `validated_at`.
- Database column: `validated_at` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L265).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
validated_at = models.DateTimeField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
