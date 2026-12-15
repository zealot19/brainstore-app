# fleet.VehicleDocument.document_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this fleet.VehicleDocument record to its associated document type (fleet.DocumentType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A vehicle’s numbered/dated document, used for expiry alerts and departure readiness.

## Definition

- Display label: **Type configurable**.
- Django type: `ForeignKey`.
- Model attribute: `document_type`; stored value attribute: `document_type_id`.
- Database column: `document_type_id` in `fleet_vehicledocument`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [fleet.DocumentType](../DocumentType/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L128).
- Model behavior: [document_label()](../../../../apps/fleet/models.py#L138).
- Model behavior: [clean()](../../../../apps/fleet/models.py#L145).
- Model behavior: [__str__()](../../../../apps/fleet/models.py#L174).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
document_type = models.ForeignKey(DocumentType, verbose_name="Type configurable", null=True, blank=True, on_delete=models.PROTECT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
