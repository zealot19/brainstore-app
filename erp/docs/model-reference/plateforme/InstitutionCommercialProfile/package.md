# plateforme.InstitutionCommercialProfile.package

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this plateforme.InstitutionCommercialProfile record to its associated commercial package (plateforme.CommercialPackage). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** The commercial offer assigned to a tenant company.

## Definition

- Display label: **Offre commerciale**.
- Django type: `ForeignKey`.
- Model attribute: `package`; stored value attribute: `package_id`.
- Database column: `package_id` in `plateforme_institutioncommercialprofile`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [plateforme.CommercialPackage](../CommercialPackage/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"institutions"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L240).
- ORM reference: [update_or_create()](../../../../apps/plateforme/services/institutions.py#L43).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
package = models.ForeignKey(CommercialPackage, null=True, blank=True, on_delete=models.PROTECT,
                                related_name="institutions", verbose_name="Offre commerciale")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
