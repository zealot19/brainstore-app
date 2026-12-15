# hr.LeaveRequest.comments

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields.

**Model context:** A requested/approved employee leave period and any associated allowance payout details.

## Definition

- Display label: **Commentaires**.
- Django type: `TextField`.
- Model attribute: `comments`; stored value attribute: `comments`.
- Database column: `comments` in `hr_leaverequest`.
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

- [Declaration](../../../../apps/hr/models.py#L691).
- ORM reference: [__init__()](../../../../apps/espace/views.py#L381).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
comments = models.TextField("Commentaires", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
