# business.Document.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **kind**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| REQUEST | Demande de prix |
| QUOTE | Devis |
| ORDER | Commande |
| DELIVERY | Livraison |
| RETURN | Retour |
| INVOICE | Facture |
| CREDIT_NOTE | Avoir |
| CONTRACT | Contrat d'abonnement |
| TEMP_INVOICE | Facture temporaire |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L445).
- Model behavior: [rest()](../../../../apps/business/models.py#L526).
- Model behavior: [is_first_status()](../../../../apps/business/models.py#L535).
- Model behavior: [status_label()](../../../../apps/business/models.py#L538).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L293).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L375).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L127).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L488).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L498).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L588).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L609).
- ORM reference: [__init__()](../../../../apps/business/documents.py#L366).
- 11 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField(max_length=12, choices=KINDS, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
