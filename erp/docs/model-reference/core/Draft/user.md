# core.Draft.user

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user who owns and can resume this unfinished form.

**Model context:** A user’s unfinished form data for a screen, separate from a saved business record.

## Definition

- Display label: **user**.
- Django type: `ForeignKey`.
- Model attribute: `user`; stored value attribute: `user_id`.
- Database column: `user_id` in `core_draft`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"drafts"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L249).
- ORM reference: [get_or_create()](../../../../apps/business/pos_recovery.py#L26).
- ORM reference: [filter()](../../../../apps/business/pos_recovery.py#L51).
- ORM reference: [filter()](../../../../apps/business/subscriptions.py#L220).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="drafts")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
