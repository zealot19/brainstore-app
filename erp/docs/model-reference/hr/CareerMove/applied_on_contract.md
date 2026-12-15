# hr.CareerMove.applied_on_contract

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Records whether the dated HR decision has actually changed the employment contract, distinct from merely saving/approving the decision record.

**Model context:** A dated promotion/reclassification decision with new compensation/job values and a reversible previous-value snapshot.

## Definition

- Display label: **applied on contract**.
- Django type: `BooleanField`.
- Model attribute: `applied_on_contract`; stored value attribute: `applied_on_contract`.
- Database column: `applied_on_contract` in `hr_careermove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L752).
- ORM reference: [filter()](../../../../apps/hr/services.py#L472).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
applied_on_contract = models.BooleanField(default=False, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
