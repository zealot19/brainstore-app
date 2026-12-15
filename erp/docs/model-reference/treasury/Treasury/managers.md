# treasury.Treasury.managers

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The explicitly assigned user managers for this resource. The relevant service combines this list with normal module/action privileges; an empty-list policy depends on that resource.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **Gestionnaires**.
- Django type: `ManyToManyField`.
- Model attribute: `managers`; stored value attribute: `managers`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `"managed_treasuries"` (`+` suppresses a reverse accessor).
- Intermediate model: [treasury.Treasury_managers](../Treasury_managers/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L38).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
managers = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name="managed_treasuries",
                                      verbose_name="Gestionnaires")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
