# treasury.TreasurySettings.partial_withdrawal

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the branch permits releasing part of a received parcel’s remaining pieces instead of requiring the complete balance.

**Model context:** A branch’s shift length and whether partial parcel withdrawals are allowed.

## Definition

- Display label: **Retrait partiel des colis**.
- Django type: `BooleanField`.
- Model attribute: `partial_withdrawal`; stored value attribute: `partial_withdrawal`.
- Database column: `partial_withdrawal` in `treasury_treasurysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L212).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
partial_withdrawal = models.BooleanField('Retrait partiel des colis', default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
