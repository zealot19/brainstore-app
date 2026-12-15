# accounting.EntryTemplate.edit_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether a template allows free line editing or controls its lines according to its configured flows.

**Model context:** A reusable accounting-entry scheme, its editable/controlled behavior and required evidence.

## Definition

- Display label: **Type d'édition**.
- Django type: `CharField`.
- Model attribute: `edit_mode`; stored value attribute: `edit_mode`.
- Database column: `edit_mode` in `accounting_entrytemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"FREE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| FREE | Édition libre |
| CONTROLLED | Édition contrôlée |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L176).
- ORM reference: [get_or_create()](../../../../apps/accounting/seeds.py#L287).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
edit_mode = models.CharField("Type d'édition", max_length=10, default=FREE,
                                 choices=[(FREE, "Édition libre"), (CONTROLLED, "Édition contrôlée")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
