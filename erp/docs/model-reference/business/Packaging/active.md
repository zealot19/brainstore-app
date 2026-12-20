# business.Packaging.active

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off.

**Model context:** A stocked/depositable packaging reference distinct from the goods it accompanies.

## Definition

- Display label: **Actif**.
- Django type: `BooleanField`.
- Model attribute: `active`; stored value attribute: `active`.
- Database column: `active` in `business_packaging`.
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

- [Declaration](../../../../apps/business/models.py#L291).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L221).
- ORM reference: [filter()](../../../../apps/business/reports.py#L174).
- ORM reference: [filter()](../../../../apps/business/views.py#L219).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
active = models.BooleanField("Actif", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
