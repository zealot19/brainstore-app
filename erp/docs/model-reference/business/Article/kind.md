# business.Article.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Type d'article**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"GOODS"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| GOODS | Marchandise |
| RAW_MATERIAL | Matière première |
| PRODUCT | Produit |
| SERVICE | Service |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L218).
- Model behavior: [stocked()](../../../../apps/business/models.py#L263).
- ORM reference: [get_or_create()](../../../../apps/business/seeds.py#L41).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField("Type d'article", max_length=12, default=GOODS,
                            choices=[(GOODS, "Marchandise"), (RAW, "Matière première"), (PRODUCT, "Produit"), (SERVICE, "Service")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
