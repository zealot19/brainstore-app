# accounting.EntryTemplate.required_documents

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The expected supporting-document descriptions, one per line, used when checking entry evidence.

**Model context:** A reusable accounting-entry scheme, its editable/controlled behavior and required evidence.

## Definition

- Display label: **Pièces justificatives attendues (une par ligne)**.
- Django type: `TextField`.
- Model attribute: `required_documents`; stored value attribute: `required_documents`.
- Database column: `required_documents` in `accounting_entrytemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L183).
- ORM reference: [get_or_create()](../../../../apps/accounting/seeds.py#L287).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
required_documents = models.TextField("Pièces justificatives attendues (une par ligne)", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
