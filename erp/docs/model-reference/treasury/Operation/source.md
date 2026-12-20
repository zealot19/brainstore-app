# treasury.Operation.source

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The producing workflow category (manual, road fee, refund, cash gap, session transfer, payroll, commerce or reversal), used to trace and classify shared cash movements.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **source**.
- Django type: `CharField`.
- Model attribute: `source`; stored value attribute: `source`.
- Database column: `source` in `treasury_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MANUAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **16** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MANUAL | Saisie |
| ROAD_FEE_AUTO | Frais de route automatiques |
| REFUND | Remboursement |
| CASH_GAP | Écart de caisse |
| SESSION_TRANSFER | Fermeture de caisse |
| REVERSAL | Contre-passation |
| PAYROLL | Paiement Talencia |
| BUSINESS | Mercantis |
| MOBILE_MONEY | Mobile Money vérifié |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=16, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L167).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L157).
- ORM reference: [create()](../../../../apps/treasury/services.py#L178).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L255).
- ORM reference: [create()](../../../../apps/treasury/services.py#L302).
- ORM reference: [filter()](../../../../apps/trips/services.py#L125).
- ORM reference: [filter()](../../../../apps/trips/services.py#L298).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source = models.CharField(max_length=16, choices=SOURCES, default="MANUAL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
