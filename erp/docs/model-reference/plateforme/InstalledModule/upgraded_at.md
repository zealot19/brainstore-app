# plateforme.InstalledModule.upgraded_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When the installed module’s version was last upgraded.

**Model context:** The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.

## Definition

- Display label: **Mis à jour le**.
- Django type: `DateTimeField`.
- Model attribute: `upgraded_at`; stored value attribute: `upgraded_at`.
- Database column: `upgraded_at` in `plateforme_installedmodule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L27).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
upgraded_at = models.DateTimeField("Mis à jour le", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
