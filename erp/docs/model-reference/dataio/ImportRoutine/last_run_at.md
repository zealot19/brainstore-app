# dataio.ImportRoutine.last_run_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When the import/export routine last ran according to its management workflow.

**Model context:** A reusable import/export definition: target table, columns, related tables and default values.

## Definition

- Display label: **Dernière exécution**.
- Django type: `DateTimeField`.
- Model attribute: `last_run_at`; stored value attribute: `last_run_at`.
- Database column: `last_run_at` in `dataio_importroutine`.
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

- [Declaration](../../../../apps/dataio/models.py#L21).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_run_at = models.DateTimeField("Dernière exécution", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
