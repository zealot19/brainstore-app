# iam.User.branches

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The additional company branches assigned to the user for branch-scoped access.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Agences autorisées**.
- Django type: `ManyToManyField`.
- Model attribute: `branches`; stored value attribute: `branches`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [core.Branch](../../core/Branch/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `"users"` (`+` suppresses a reverse accessor).
- Intermediate model: [iam.User_branches](../User_branches/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L176).
- ORM reference: [filter()](../../../../apps/core/services/references.py#L70).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
branches = models.ManyToManyField("core.Branch", blank=True, related_name="users", verbose_name="Agences autorisées")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
