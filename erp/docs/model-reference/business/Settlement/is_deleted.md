# business.Settlement.is_deleted

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row.

**Model context:** A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.

## Definition

- Display label: **is deleted**.
- Django type: `BooleanField`.
- Model attribute: `is_deleted`; stored value attribute: `is_deleted`.
- Database column: `is_deleted` in `business_settlement`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models_base.py#L53).
- Declared on `core.BaseModel`; included here because the concrete model inherits/clones the field.
- Model behavior: [soft_delete()](../../../../apps/core/models_base.py#L81).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L348).
- ORM reference: [filter()](../../../../apps/business/documents.py#L39).
- ORM reference: [filter()](../../../../apps/business/documents.py#L61).
- ORM reference: [filter()](../../../../apps/business/documents.py#L75).
- ORM reference: [filter()](../../../../apps/business/reports.py#L55).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_deleted = models.BooleanField(default=False, editable=False, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
