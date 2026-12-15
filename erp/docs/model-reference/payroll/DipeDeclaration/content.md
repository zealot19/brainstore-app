# payroll.DipeDeclaration.content

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The generated declaration text itself, retained for later download/review. Storing it does not submit it to an external authority.

**Model context:** A stored monthly declaration-file result, generation inputs and totals; storage does not prove external filing.

## Definition

- Display label: **content**.
- Django type: `TextField`.
- Model attribute: `content`; stored value attribute: `content`.
- Database column: `content` in `payroll_dipedeclaration`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L246).
- ORM reference: [create()](../../../../apps/payroll/views.py#L272).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
content = models.TextField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
