# dataio.ImportJob.mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Chooses importing valid rows only or all-or-nothing behavior when an error occurs, according to the importer’s transaction handling.

**Model context:** The uploaded source, preview, validation report, pre-import backup and outcome of an import attempt.

## Definition

- Display label: **mode**.
- Django type: `CharField`.
- Model attribute: `mode`; stored value attribute: `mode`.
- Database column: `mode` in `dataio_importjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"VALID_ONLY"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **16** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| VALID_ONLY | Importer les lignes valides seulement |
| ALL_OR_NOTHING | Tout ou rien (annuler si une erreur) |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=16, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L64).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
mode = models.CharField(max_length=16, choices=MODES, default=VALID_ONLY)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
