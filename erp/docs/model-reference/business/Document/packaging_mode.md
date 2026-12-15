# business.Document.packaging_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The commercial document’s packaging arrangement, such as sale/deposit treatment where supported.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Emballages**.
- Django type: `CharField`.
- Model attribute: `packaging_mode`; stored value attribute: `packaging_mode`.
- Database column: `packaging_mode` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"NONE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **7** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| NONE | Aucun |
| DEPOSIT | Emballages consignés |
| SOLD | Emballages vendus |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=7, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L470).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
packaging_mode = models.CharField("Emballages", max_length=7, default="NONE",
                                      choices=[("NONE", "Aucun"), ("DEPOSIT", "Emballages consignés"), ("SOLD", "Emballages vendus")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
