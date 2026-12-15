# iam.User.profiles

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company access profiles assigned to the user; their module/function/privilege memberships contribute to effective permissions.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Profils**.
- Django type: `ManyToManyField`.
- Model attribute: `profiles`; stored value attribute: `profiles`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [iam.Profile](../Profile/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `"users"` (`+` suppresses a reverse accessor).
- Intermediate model: [iam.User_profiles](../User_profiles/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L177).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
profiles = models.ManyToManyField(Profile, blank=True, related_name="users", verbose_name="Profils")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
