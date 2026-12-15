# hr.PersonDocument.uploaded_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this document upload was recorded.

**Model context:** A file stored in an employee dossier, with category and expiry evidence.

## Definition

- Display label: **uploaded at**.
- Django type: `DateTimeField`.
- Model attribute: `uploaded_at`; stored value attribute: `uploaded_at`.
- Database column: `uploaded_at` in `hr_persondocument`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L538).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
uploaded_at = models.DateTimeField(default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
