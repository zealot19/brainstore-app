# business.Numbering.mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The workflow mode selecting how the owning operation is processed. The exact stored codes and meanings are listed below.

**Model context:** A per-document-object manual/automatic/semi-automatic numbering format.

## Definition

- Display label: **mode**.
- Django type: `CharField`.
- Model attribute: `mode`; stored value attribute: `mode`.
- Database column: `mode` in `business_numbering`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"AUTO"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **6** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MANUAL | Manuel |
| AUTO | Automatique |
| SEMI | Semi-automatique |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=6, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L94).
- ORM reference: [get_or_create()](../../../../apps/business/seeds.py#L29).
- ORM reference: [create()](../../../../apps/business/services.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
mode = models.CharField(max_length=6, default="AUTO",
                            choices=[("MANUAL", "Manuel"), ("AUTO", "Automatique"), ("SEMI", "Semi-automatique")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
