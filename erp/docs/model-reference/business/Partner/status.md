# business.Partner.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `business_partner`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"ACTIVE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| ACTIVE | Actif |
| TRASHED | Corbeille |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L160).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L228).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L581).
- ORM reference: [filter()](../../../../apps/business/forms.py#L319).
- ORM reference: [filter()](../../../../apps/business/reports.py#L108).
- ORM reference: [filter()](../../../../apps/business/views.py#L156).
- ORM reference: [filter()](../../../../apps/business/views.py#L411).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=8, default="ACTIVE", editable=False,
                              choices=[("ACTIVE", "Actif"), ("TRASHED", "Corbeille")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
