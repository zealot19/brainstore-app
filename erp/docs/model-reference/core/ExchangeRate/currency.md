# core.ExchangeRate.currency

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this core.ExchangeRate record to its associated Devise (core.Currency). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A dated currency conversion rate. Currency.rate selects the latest eligible rate rather than overwriting rate history.

## Definition

- Display label: **currency**.
- Django type: `ForeignKey`.
- Model attribute: `currency`; stored value attribute: `currency_id`.
- Database column: `currency_id` in `core_exchangerate`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Currency](../Currency/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"rates"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L175).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L106).
- ORM reference: [create()](../../../../apps/core/services/references.py#L28).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L47).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
currency = models.ForeignKey(Currency, on_delete=models.CASCADE, related_name="rates")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
