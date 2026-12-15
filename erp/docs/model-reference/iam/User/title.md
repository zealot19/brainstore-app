# iam.User.title

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The person’s civility/honorific code, such as Monsieur/Madame. It is not a job title or message title.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Civilité**.
- Django type: `CharField`.
- Model attribute: `title`; stored value attribute: `title`.
- Database column: `title` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MR"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **5** characters.

**Source comment:** Étape 1 — Identité

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MR | M. |
| MRS | Mme |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=5, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L154).
- Model behavior: [title_label()](../../../../apps/iam/models.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
title = models.CharField("Civilité", max_length=5, choices=TITLES, default=MR)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
