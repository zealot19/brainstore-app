# documents.PrintSettings.courier_signatures

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configurable signature-label entries used on supported parcel/baggage documents.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Signatures colis / bagages**.
- Django type: `JSONField`.
- Model attribute: `courier_signatures`; stored value attribute: `courier_signatures`.
- Database column: `courier_signatures` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L91).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
courier_signatures = models.JSONField('Signatures colis / bagages', default=list, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
