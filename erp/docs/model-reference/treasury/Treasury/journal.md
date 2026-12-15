# treasury.Treasury.journal

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The accounting journal used by this account/entry/import, including its manager, type and account-prefix controls.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **Journal comptable**.
- Django type: `ForeignKey`.
- Model attribute: `journal`; stored value attribute: `journal_id`.
- Database column: `journal_id` in `treasury_treasury`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [accounting.Journal](../../accounting/Journal/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L29).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
journal = models.ForeignKey('accounting.Journal', verbose_name='Journal comptable', null=True, blank=True, on_delete=models.PROTECT, related_name='+')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
