# hr.PersonDocument.doc_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The HR dossier document category, such as identity, contract or qualification evidence; it is distinct from a printable document-layout type.

**Model context:** A file stored in an employee dossier, with category and expiry evidence.

## Definition

- Display label: **Type**.
- Django type: `CharField`.
- Model attribute: `doc_type`; stored value attribute: `doc_type`.
- Database column: `doc_type` in `hr_persondocument`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"OTHER"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **16** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| SIGNED_CONTRACT | Contrat signé |
| ID_CARD | CNI |
| DIPLOMA | Diplôme |
| MEDICAL_CERT | Certificat médical |
| OTHER | Autre |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=16, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L532).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
doc_type = models.CharField("Type", max_length=16, choices=DOC_TYPES, default="OTHER")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
