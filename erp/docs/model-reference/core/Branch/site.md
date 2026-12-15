# core.Branch.site

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The replication site associated with this business branch, linking operational scope with instance synchronization topology.

**Model context:** A shared company branch/site used to scope users, operations and reports across modules.

## Definition

- Display label: **Site de réplication**.
- Django type: `ForeignKey`.
- Model attribute: `site`; stored value attribute: `site_id`.
- Database column: `site_id` in `core_branch`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [sync.Site](../../sync/Site/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"branches"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L131).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
site = models.ForeignKey("sync.Site", null=True, blank=True, on_delete=models.SET_NULL, related_name="branches",
                             verbose_name="Site de réplication")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
