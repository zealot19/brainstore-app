# fleet.InterventionType.category

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this intervention type represents service, a contract, or both, used for fleet classification.

**Model context:** An intervention category with optional distance/time service intervals.

## Definition

- Display label: **Catégorie**.
- Django type: `CharField`.
- Model attribute: `category`; stored value attribute: `category`.
- Database column: `category` in `fleet_interventiontype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"BOTH"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| SERVICE | Entretien |
| CONTRACT | Contrat |
| BOTH | Les deux |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/catalog_models.py#L87).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
category = models.CharField('Catégorie', max_length=10, choices=[('SERVICE', 'Entretien'), ('CONTRACT', 'Contrat'), ('BOTH', 'Les deux')], default='BOTH')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
