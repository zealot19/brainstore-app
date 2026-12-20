# accounting.EntryTemplateLine.required

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this template flow must be provided when an entry is checked against the model.

**Model context:** One expected debit/credit/balancing flow in an entry template, with allowed account prefixes.

## Definition

- Display label: **Obligatoire**.
- Django type: `BooleanField`.
- Model attribute: `required`; stored value attribute: `required`.
- Database column: `required` in `accounting_entrytemplateline`.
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

- [Declaration](../../../../apps/accounting/models.py#L201).
- ORM reference: [create()](../../../../apps/accounting/seeds.py#L292).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
required = models.BooleanField("Obligatoire", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
