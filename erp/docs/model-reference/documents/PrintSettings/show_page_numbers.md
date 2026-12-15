# documents.PrintSettings.show_page_numbers

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether supported paged documents include page numbering.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Afficher les numéros de page**.
- Django type: `BooleanField`.
- Model attribute: `show_page_numbers`; stored value attribute: `show_page_numbers`.
- Database column: `show_page_numbers` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L94).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
show_page_numbers = models.BooleanField('Afficher les numéros de page', default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
