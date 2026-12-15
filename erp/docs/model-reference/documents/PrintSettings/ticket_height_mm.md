# documents.PrintSettings.ticket_height_mm

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured ticket paper height in millimetres.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Hauteur billet (mm)**.
- Django type: `DecimalField`.
- Model attribute: `ticket_height_mm`; stored value attribute: `ticket_height_mm`.
- Database column: `ticket_height_mm` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `82.55`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L82).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
ticket_height_mm = models.DecimalField('Hauteur billet (mm)', max_digits=6, decimal_places=2, default=82.55)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
