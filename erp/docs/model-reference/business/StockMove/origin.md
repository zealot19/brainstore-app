# business.StockMove.origin

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The source classification of the backup or stock movement; exact codes below identify which workflow created it.

**Model context:** An append-only stock movement with before/after quantities, costing and reversal lineage.

## Definition

- Display label: **Origine**.
- Django type: `CharField`.
- Model attribute: `origin`; stored value attribute: `origin`.
- Database column: `origin` in `business_stockmove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **14** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| OPENING | Stock initial |
| DELIVERY | Livraison |
| RETURN | Retour |
| DIRECT_INVOICE | Facture directe |
| POS | Vente comptoir |
| MANUAL_IN | Entrée manuelle |
| MANUAL_OUT | Sortie manuelle |
| TRANSFORMATION | Transformation |
| COUNT | Inventaire |
| DEPOSIT | Consigne d'emballages |
| REVERSAL | Annulation |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=14, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L372).
- ORM reference: [filter()](../../../../apps/business/reports.py#L297).
- ORM reference: [create()](../../../../apps/business/stock.py#L74).
- ORM reference: [filter()](../../../../apps/business/stock.py#L244).
- ORM reference: [filter()](../../../../apps/business/stock.py#L246).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
origin = models.CharField("Origine", max_length=14, choices=MOVE_ORIGINS)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
