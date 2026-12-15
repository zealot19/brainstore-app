# business.Document.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| ACTIVE | En cours |
| CANCELLED | Annulé |
| DELIVERED | Livrée |
| DRAFT | Non validé |
| FINAL | Définitive |
| NOT_DELIVERED | Non livrée |
| NOT_RETURNED | Non retourné |
| OPEN | Non traitée |
| PAID | Réglé |
| PARTIALLY_DELIVERED | Partiellement livrée |
| PARTIALLY_PAID | Partiellement réglée |
| PROCESSED | Traitée |
| RETURNED | Retourné |
| SUSPENDED | Suspendu |
| TERMINATED | Terminé |
| TO_VALIDATE | À valider |
| UNPAID | Non réglé |
| VALIDATED | Validé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L453).
- Model behavior: [is_first_status()](../../../../apps/business/models.py#L535).
- Model behavior: [status_label()](../../../../apps/business/models.py#L538).
- ORM reference: [__init__()](../../../../apps/business/documents.py#L366).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=20, choices=STATUS_CHOICES)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
