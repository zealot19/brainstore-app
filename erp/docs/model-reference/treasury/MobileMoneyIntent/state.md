# treasury.MobileMoneyIntent.state

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Internal verified lifecycle state; PENDING or REVIEW is not proof of payment.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `state`; stored value attribute: `state`.
- Database column: `state` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"PENDING"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| PENDING | En attente |
| SUCCEEDED | Confirmé |
| FAILED | Échoué |
| REVERSED | Remboursé |
| REVIEW | À vérifier |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L304).
- ORM reference: [filter()](../../../../apps/plateforme/management/commands/reconcile_mobile_money.py#L18).
- ORM reference: [filter()](../../../../apps/treasury/momo.py#L100).
- ORM reference: [filter()](../../../../apps/treasury/momo.py#L165).
- ORM reference: [filter()](../../../../apps/treasury/momo_views.py#L59).
- ORM reference: [filter()](../../../../apps/treasury/momo_views.py#L134).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
state=models.CharField('Statut',max_length=12,default='PENDING',choices=[('PENDING','En attente'),('SUCCEEDED','Confirmé'),('FAILED','Échoué'),('REVERSED','Remboursé'),('REVIEW','À vérifier')])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
