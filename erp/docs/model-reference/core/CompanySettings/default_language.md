# core.CompanySettings.default_language

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company’s printed-document language. The user’s interface language is configured independently.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Langue des documents imprimés**.
- Django type: `CharField`.
- Model attribute: `default_language`; stored value attribute: `default_language`.
- Database column: `default_language` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"fr-FR"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **5** characters.

**Source help text:** Factures, bulletins, reçus, tickets et états imprimés sont édités dans cette langue, quelle que soit la langue d'interface de l'utilisateur.

**Source comment:** Régionalisation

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

- [Declaration](../../../../apps/core/models.py#L80).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
default_language = models.CharField("Langue des documents imprimés", max_length=5, choices=LANGUAGES, default="fr-FR",
                                        help_text="Factures, bulletins, reçus, tickets et états imprimés sont édités dans cette "
                                                  "langue, quelle que soit la langue d'interface de l'utilisateur.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
