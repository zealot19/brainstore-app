# accounting.FiscalYear.tax_regime

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured tax-regime category attached to the accounting exercise.

**Model context:** An accounting exercise with dates, open/closed state and stored closing result/snapshot.

## Definition

- Display label: **Régime d'imposition**.
- Django type: `CharField`.
- Model attribute: `tax_regime`; stored value attribute: `tax_regime`.
- Database column: `tax_regime` in `accounting_fiscalyear`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"REAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| REAL | Réel |
| SIMPLIFIED | Simplifié |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L74).
- ORM reference: [create()](../../../../apps/accounting/services.py#L802).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
tax_regime = models.CharField("Régime d'imposition", max_length=10, default="REAL",
                                  choices=[("REAL", "Réel"), ("SIMPLIFIED", "Simplifié")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
