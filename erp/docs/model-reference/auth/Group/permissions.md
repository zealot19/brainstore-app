# auth.Group.permissions

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this auth.Group record to its associated permission (auth.Permission). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** Django’s framework permission group; application company profiles are separate iam.Profile records.

## Definition

- Display label: **permissions**.
- Django type: `ManyToManyField`.
- Model attribute: `permissions`; stored value attribute: `permissions`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [auth.Permission](../Permission/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- Intermediate model: [auth.Group_permissions](../Group_permissions/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L121).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
permissions = models.ManyToManyField(
        Permission,
        verbose_name=_("permissions"),
        blank=True,
    )
```

---

[How the modules communicate](../../99-intermodule-communication.md)
