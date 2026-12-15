# dataio.ImportRoutineField.target_field

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The model field/path to receive this import source column after its transformation.

**Model context:** One source-column-to-model-field mapping, with its conversion rule.

## Definition

- Display label: **Champ cible**.
- Django type: `CharField`.
- Model attribute: `target_field`; stored value attribute: `target_field`.
- Database column: `target_field` in `dataio_importroutinefield`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L40).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L141).
- ORM reference: [__init__()](../../../../apps/dataio/services.py#L72).
- ORM reference: [create()](../../../../apps/dataio/services.py#L344).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
target_field = models.CharField("Champ cible", max_length=120)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
