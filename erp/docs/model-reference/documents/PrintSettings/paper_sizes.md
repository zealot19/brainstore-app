# documents.PrintSettings.paper_sizes

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A mapping from document type code to width/height in millimetres. A zero height represents a thermal roll where the print service supports it.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Formats papier**.
- Django type: `JSONField`.
- Model attribute: `paper_sizes`; stored value attribute: `paper_sizes`.
- Database column: `paper_sizes` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L97).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
paper_sizes = models.JSONField('Formats papier', default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
