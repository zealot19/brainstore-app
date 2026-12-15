# documents.PrintSettings.ticket_width_mm

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured ticket paper width in millimetres, distinct from legacy template pixel dimensions.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Largeur billet (mm)**.
- Django type: `DecimalField`.
- Model attribute: `ticket_width_mm`; stored value attribute: `ticket_width_mm`.
- Database column: `ticket_width_mm` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `203`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
ticket_width_mm = models.DecimalField('Largeur billet (mm)', max_digits=6, decimal_places=2, default=203)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
