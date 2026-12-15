# iam.User.must_change_password

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Requires the user to replace the password through the account-change flow before continuing normal work.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **must change password**.
- Django type: `BooleanField`.
- Model attribute: `must_change_password`; stored value attribute: `must_change_password`.
- Database column: `must_change_password` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L172).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
must_change_password = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
