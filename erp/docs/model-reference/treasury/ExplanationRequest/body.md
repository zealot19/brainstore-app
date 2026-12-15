# treasury.ExplanationRequest.body

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stored message/notice content delivered or displayed by the owning communication workflow.

**Model context:** A formal request to explain a cash discrepancy, with due time and response state.

## Definition

- Display label: **Contenu**.
- Django type: `TextField`.
- Model attribute: `body`; stored value attribute: `body`.
- Database column: `body` in `treasury_explanationrequest`.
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

- [Declaration](../../../../apps/treasury/models.py#L122).
- ORM reference: [create()](../../../../apps/treasury/services.py#L222).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
body = models.TextField("Contenu", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
