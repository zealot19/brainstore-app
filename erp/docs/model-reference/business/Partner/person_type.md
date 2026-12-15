# business.Partner.person_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the commercial partner is a natural person or legal organization.

**Model context:** A commerce customer or supplier with credit, tax, payment, bank and delivery terms.

## Definition

- Display label: **Type de personne**.
- Django type: `CharField`.
- Model attribute: `person_type`; stored value attribute: `person_type`.
- Database column: `person_type` in `business_partner`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"LEGAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **7** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| LEGAL | Morale |
| NATURAL | Physique |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=7, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L133).
- ORM reference: [create()](../../../../apps/business/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
person_type = models.CharField("Type de personne", max_length=7, default="LEGAL",
                                   choices=[("LEGAL", "Morale"), ("NATURAL", "Physique")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
