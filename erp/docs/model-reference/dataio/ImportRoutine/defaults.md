# dataio.ImportRoutine.defaults

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Text assignments such as table.field=value, with supported values/constants including now(), current_user and current_branch. These are parsed by the importer, not arbitrary Python code.

**Model context:** A reusable import/export definition: target table, columns, related tables and default values.

## Definition

- Display label: **Valeurs par défaut (table.champ=valeur,…)**.
- Django type: `TextField`.
- Model attribute: `defaults`; stored value attribute: `defaults`.
- Database column: `defaults` in `dataio_importroutine`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** Constantes, now(), current_user, current_branch

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L19).
- ORM reference: [update_or_create()](../../../../apps/dataio/services.py#L200).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
defaults = models.TextField("Valeurs par défaut (table.champ=valeur,…)", blank=True,
                                help_text="Constantes, now(), current_user, current_branch")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
