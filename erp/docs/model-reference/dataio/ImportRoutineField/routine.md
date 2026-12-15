# dataio.ImportRoutineField.routine

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this dataio.ImportRoutineField record to its associated Routine d'import (dataio.ImportRoutine). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** One source-column-to-model-field mapping, with its conversion rule.

## Definition

- Display label: **routine**.
- Django type: `ForeignKey`.
- Model attribute: `routine`; stored value attribute: `routine_id`.
- Database column: `routine_id` in `dataio_importroutinefield`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [dataio.ImportRoutine](../ImportRoutine/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"fields"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L37).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L141).
- ORM reference: [create()](../../../../apps/dataio/services.py#L344).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
routine = models.ForeignKey(ImportRoutine, on_delete=models.CASCADE, related_name="fields")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
