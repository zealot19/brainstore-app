# iam.User.default_branch

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The branch proposed as the user’s principal working agency; access still depends on the account’s allowed branches and permissions.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Agence principale**.
- Django type: `ForeignKey`.
- Model attribute: `default_branch`; stored value attribute: `default_branch_id`.
- Database column: `default_branch_id` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Branch](../../core/Branch/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L174).
- ORM reference: [__init__()](../../../../apps/core/management/commands/init_erp.py#L115).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L55).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
default_branch = models.ForeignKey("core.Branch", null=True, on_delete=models.PROTECT, related_name="+",
                                       verbose_name="Agence principale")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
