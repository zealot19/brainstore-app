# business.Partner.counter_customer

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks the generic walk-in customer used by the point-of-sale flow rather than a specifically identified customer account.

**Model context:** A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

## Definition

- Display label: **counter customer**.
- Django type: `BooleanField`.
- Model attribute: `counter_customer`; stored value attribute: `counter_customer`.
- Database column: `counter_customer` in `business_partner`.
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

- [Declaration](../../../../apps/business/models.py#L159).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L581).
- ORM reference: [filter()](../../../../apps/business/forms.py#L319).
- ORM reference: [filter()](../../../../apps/business/services.py#L180).
- ORM reference: [create()](../../../../apps/business/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
counter_customer = models.BooleanField(default=False, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
