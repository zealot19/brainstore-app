# business.Article.period

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recurrence unit for subscription-capable catalogue items (day/week/month/year), not a payroll YYYY-MM key.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Périodicité**.
- Django type: `CharField`.
- Model attribute: `period`; stored value attribute: `period`.
- Database column: `period` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MONTH"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **5** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| DAY | Jour |
| WEEK | Semaine |
| MONTH | Mois |
| YEAR | Année |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=5, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L243).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
period = models.CharField("Périodicité", max_length=5, default="MONTH", blank=True,
                              choices=[("DAY", "Jour"), ("WEEK", "Semaine"), ("MONTH", "Mois"), ("YEAR", "Année")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
