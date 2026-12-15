# iam.ProfileModule.profile

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this iam.ProfileModule record to its associated Profil (iam.Profile). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A profile’s enabled module membership; enabling a module alone does not grant every action.

## Definition

- Display label: **profile**.
- Django type: `ForeignKey`.
- Model attribute: `profile`; stored value attribute: `profile_id`.
- Database column: `profile_id` in `iam_profilemodule`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.Profile](../Profile/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"module_grants"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L109).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L49).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L167).
- ORM reference: [create()](../../../../apps/iam/services/privileges.py#L169).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="module_grants")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
