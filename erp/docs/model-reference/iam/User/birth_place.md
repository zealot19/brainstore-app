# iam.User.birth_place

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded place of birth used in identity details.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Lieu de naissance**.
- Django type: `CharField`.
- Model attribute: `birth_place`; stored value attribute: `birth_place`.
- Database column: `birth_place` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L161).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
birth_place = models.CharField("Lieu de naissance", max_length=60, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
