# core.Attachment.object_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The application/model discriminator used with object_id to identify the affected/attached record across modules.

**Model context:** An uploaded file attached by object type and UUID to a record in any module.

## Definition

- Display label: **object type**.
- Django type: `CharField`.
- Model attribute: `object_type`; stored value attribute: `object_type`.
- Database column: `object_type` in `core_attachment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L231).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L440).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L598).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L125).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L377).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L575).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L265).
- ORM reference: [filter()](../../../../apps/ui/crud.py#L505).
- ORM reference: [__init__()](../../../../apps/ui/views.py#L110).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
object_type = models.CharField(max_length=60, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
