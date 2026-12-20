# accounting.AccountingSettings.current_year

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company’s selected accounting exercise used as the default context for entry/report operations.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Exercice courant**.
- Django type: `ForeignKey`.
- Model attribute: `current_year`; stored value attribute: `current_year_id`.
- Database column: `current_year_id` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [accounting.FiscalYear](../FiscalYear/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L27).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
current_year = models.ForeignKey("FiscalYear", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                     verbose_name="Exercice courant")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
