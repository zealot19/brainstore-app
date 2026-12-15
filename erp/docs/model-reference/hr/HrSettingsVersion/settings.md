# hr.HrSettingsVersion.settings

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this hr.HrSettingsVersion record to its associated hr settings (hr.HrSettings). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A saved version of HR settings used to trace configuration changes.

## Definition

- Display label: **settings**.
- Django type: `ForeignKey`.
- Model attribute: `settings`; stored value attribute: `settings_id`.
- Database column: `settings_id` in `hr_hrsettingsversion`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.HrSettings](../HrSettings/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"versions"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L114).
- ORM reference: [create()](../../../../apps/hr/views.py#L34).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
settings = models.ForeignKey(HrSettings, on_delete=models.CASCADE, related_name="versions")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
