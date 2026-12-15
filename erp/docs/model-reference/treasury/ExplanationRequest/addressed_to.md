# treasury.ExplanationRequest.addressed_to

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this treasury.ExplanationRequest record to its associated Utilisateur (iam.User). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A formal request to explain a cash discrepancy, with due time and response state.

## Definition

- Display label: **Destinataire**.
- Django type: `ForeignKey`.
- Model attribute: `addressed_to`; stored value attribute: `addressed_to_id`.
- Database column: `addressed_to_id` in `treasury_explanationrequest`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"explanation_requests"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L125).
- ORM reference: [create()](../../../../apps/treasury/services.py#L222).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
addressed_to = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                                     verbose_name="Destinataire",
                                     related_name="explanation_requests")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
