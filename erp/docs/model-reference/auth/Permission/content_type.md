# auth.Permission.content_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this auth.Permission record to its associated type de contenu (contenttypes.ContentType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** Django’s framework model permission identified by content type and codename.

## Definition

- Display label: **type de contenu**.
- Django type: `ForeignKey`.
- Model attribute: `content_type`; stored value attribute: `content_type_id`.
- Database column: `content_type_id` in `auth_permission`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [contenttypes.ContentType](../../contenttypes/ContentType/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L64).
- Model behavior: [__str__()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L79).
- Model behavior: [natural_key()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L82).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
content_type = models.ForeignKey(
        ContentType,
        models.CASCADE,
        verbose_name=_("content type"),
    )
```

---

[How the modules communicate](../../99-intermodule-communication.md)
