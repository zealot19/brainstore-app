# dataio.ImportRoutine.headers

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The ordered input-column header specification. The model helper accepts comma/semicolon-separated names and trims whitespace.

**Model context:** A reusable import/export definition: target table, columns, related tables and default values.

## Definition

- Display label: **En-têtes du fichier (ordre des colonnes)**.
- Django type: `TextField`.
- Model attribute: `headers`; stored value attribute: `headers`.
- Database column: `headers` in `dataio_importroutine`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L18).
- Model behavior: [header_list()](../../../../apps/dataio/models.py#L31).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L138).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
headers = models.TextField("En-têtes du fichier (ordre des colonnes)")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
