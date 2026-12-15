# business.Partner.registered

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the commercial partner is configured as registered for the applicable withholding/prepayment treatment.

**Model context:** A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

## Definition

- Display label: **Inscrit au fichier des contribuables**.
- Django type: `BooleanField`.
- Model attribute: `registered`; stored value attribute: `registered`.
- Database column: `registered` in `business_partner`.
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

- [Declaration](../../../../apps/business/models.py#L143).
- ORM reference: [create()](../../../../apps/business/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
registered = models.BooleanField("Inscrit au fichier des contribuables", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
