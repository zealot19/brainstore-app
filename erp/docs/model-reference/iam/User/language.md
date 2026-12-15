# iam.User.language

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user’s interface language preference; it is separate from company printed-document language.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Langue de l'interface**.
- Django type: `CharField`.
- Model attribute: `language`; stored value attribute: `language`.
- Database column: `language` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"fr-FR"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **5** characters.

**Source help text:** Modifiable à tout moment depuis le sélecteur de la barre du haut.

**Source comment:** Préférences

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| fr-FR | Français |
| en-GB | English |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=5, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L183).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
language = models.CharField("Langue de l'interface", max_length=5, choices=LANGUAGES, default="fr-FR",
                                help_text="Modifiable à tout moment depuis le sélecteur de la barre du haut.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
