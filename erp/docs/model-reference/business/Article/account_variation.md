# business.Article.account_variation

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The ledger account mapping used for this article’s inventory-value change/stock movement counterpart.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Compte de variation**.
- Django type: `CharField`.
- Model attribute: `account_variation`; stored value attribute: `account_variation`.
- Database column: `account_variation` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L249).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
account_variation = models.CharField("Compte de variation", max_length=12, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
