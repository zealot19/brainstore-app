# core.Attachment.uploaded_by

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user recorded as supplying this uploaded document.

**Model context:** An uploaded file attached by object type and UUID to a record in any module.

## Definition

- Display label: **uploaded by**.
- Django type: `ForeignKey`.
- Model attribute: `uploaded_by`; stored value attribute: `uploaded_by_id`.
- Database column: `uploaded_by_id` in `core_attachment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L237).
- ORM reference: [__init__()](../../../../apps/ui/views.py#L110).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
uploaded_by = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
