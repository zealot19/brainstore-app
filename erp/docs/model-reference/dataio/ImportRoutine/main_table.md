# dataio.ImportRoutine.main_table

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The import/export routine’s target table identifier; deployment and allow-list checks decide whether it may actually be written.

**Model context:** A reusable import/export definition: target table, columns, related tables and default values.

## Definition

- Display label: **Table principale**.
- Django type: `CharField`.
- Model attribute: `main_table`; stored value attribute: `main_table`.
- Database column: `main_table` in `dataio_importroutine`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L14).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L138).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
main_table = models.CharField("Table principale", max_length=60)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
