# business.Partner.role

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business role/classification of this record, distinct from an application permission grant unless the model is an access-control model.

**Model context:** A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

## Definition

- Display label: **role**.
- Django type: `CharField`.
- Model attribute: `role`; stored value attribute: `role`.
- Database column: `role` in `business_partner`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CUSTOMER | Client |
| SUPPLIER | Fournisseur |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L128).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L228).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L581).
- ORM reference: [filter()](../../../../apps/business/forms.py#L319).
- ORM reference: [filter()](../../../../apps/business/reports.py#L108).
- ORM reference: [filter()](../../../../apps/business/reports.py#L429).
- ORM reference: [filter()](../../../../apps/business/reports.py#L430).
- ORM reference: [filter()](../../../../apps/business/screens.py#L97).
- ORM reference: [filter()](../../../../apps/business/screens.py#L100).
- 5 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
role = models.CharField(max_length=8, choices=[(CUSTOMER, "Client"), (SUPPLIER, "Fournisseur")], editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
