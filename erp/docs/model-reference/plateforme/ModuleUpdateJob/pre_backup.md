# plateforme.ModuleUpdateJob.pre_backup

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The safety backup associated with this import/update attempt, retained so the pre-operation state can be identified.

**Model context:** Progress, pre-update backup and outcome of a module package installation/update job.

## Definition

- Display label: **pre backup**.
- Django type: `ForeignKey`.
- Model attribute: `pre_backup`; stored value attribute: `pre_backup_id`.
- Database column: `pre_backup_id` in `plateforme_moduleupdatejob`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [plateforme.Backup](../Backup/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L85).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
pre_backup = models.ForeignKey("plateforme.Backup", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
