# documents.PrintSettings.show_generated_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether supported printed documents include their generation timestamp.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Afficher la date de génération**.
- Django type: `BooleanField`.
- Model attribute: `show_generated_at`; stored value attribute: `show_generated_at`.
- Database column: `show_generated_at` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L93).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
show_generated_at = models.BooleanField('Afficher la date de génération', default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
