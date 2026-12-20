# treasury.RefundPolicy.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** A baggage/parcel refund rule defining percentage/fixed deduction according to its category.

## Definition

- Display label: **Calcul**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `treasury_refundpolicy`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"PERCENT"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| PERCENT | Pourcentage remboursé |
| FIXED | Montant remboursé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L262).
- Model behavior: [clean()](../../../../apps/treasury/models.py#L269).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField('Calcul', max_length=8, choices=[('PERCENT', 'Pourcentage remboursé'), ('FIXED', 'Montant remboursé')], default='PERCENT')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
