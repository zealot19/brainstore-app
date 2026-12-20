# plateforme.InstalledModule.backup_data_every

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured recurrence for module data backups; the stored format/choices below show the supported intervals.

**Model context:** The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.

## Definition

- Display label: **Sauvegarder les données**.
- Django type: `CharField`.
- Model attribute: `backup_data_every`; stored value attribute: `backup_data_every`.
- Database column: `backup_data_every` in `plateforme_installedmodule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"1W"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| NEVER | Jamais |
| 15MIN | Toutes les 15 minutes |
| DAILY | Chaque jour |
| 1W | Après 1 semaine |
| 2W | Après 2 semaines |
| 3W | Après 3 semaines |
| 1M | Après 1 mois |
| 2M | Après 2 mois |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L34).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
backup_data_every = models.CharField("Sauvegarder les données", max_length=10, choices=BACKUP_FREQ, default="1W")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
