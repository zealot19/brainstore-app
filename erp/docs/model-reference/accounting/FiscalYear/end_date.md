# accounting.FiscalYear.end_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The ending date of this record’s effective/event interval. Blank/null has the meaning defined by the owning workflow, rather than automatically meaning today.

**Model context:** An accounting exercise with dates, open/closed state and stored closing result/snapshot.

## Definition

- Display label: **Date de fin**.
- Django type: `DateField`.
- Model attribute: `end_date`; stored value attribute: `end_date`.
- Database column: `end_date` in `accounting_fiscalyear`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L74).
- Model behavior: [contains()](../../../../apps/accounting/models.py#L91).
- ORM reference: [create()](../../../../apps/accounting/seeds.py#L301).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L166).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L183).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L782).
- ORM reference: [create()](../../../../apps/accounting/services.py#L877).
- ORM reference: [filter()](../../../../apps/core/services/recycle_bin.py#L165).
- ORM reference: [filter()](../../../../apps/core/services/recycle_bin.py#L169).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
end_date = models.DateField("Date de fin")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
