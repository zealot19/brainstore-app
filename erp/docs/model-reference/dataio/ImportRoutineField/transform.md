# dataio.ImportRoutineField.transform

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The allow-listed conversion applied to a mapped import value; see the importer for supported transformation names.

**Model context:** One source-column-to-model-field mapping, with its conversion rule.

## Definition

- Display label: **Transformation**.
- Django type: `CharField`.
- Model attribute: `transform`; stored value attribute: `transform`.
- Database column: `transform` in `dataio_importroutinefield`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **80** characters.

**Source help text:** date:DD/MM/YYYY · upper · map:M=MASCULIN,F=FEMININ · lookup:table.champ

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L41).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L141).
- ORM reference: [create()](../../../../apps/dataio/services.py#L344).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
transform = models.CharField("Transformation", max_length=80, blank=True,
                                 help_text="date:DD/MM/YYYY · upper · map:M=MASCULIN,F=FEMININ · lookup:table.champ")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
