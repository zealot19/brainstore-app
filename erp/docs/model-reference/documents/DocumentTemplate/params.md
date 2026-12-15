# documents.DocumentTemplate.params

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Semicolon-separated key=value output options, such as orientation and margins. DocumentTemplate.params_dict parses this text; these are not JSON parameters.

**Model context:** A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.

## Definition

- Display label: **Paramètres**.
- Django type: `TextField`.
- Model attribute: `params`; stored value attribute: `params`.
- Database column: `params` in `documents_documenttemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"orientation=portrait;marges=10"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** clé=valeur;… — orientation (portrait/paysage), marges (mm), police, copies, papier

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L24).
- Model behavior: [params_dict()](../../../../apps/documents/models.py#L42).
- ORM reference: [__init__()](../../../../apps/documents/views.py#L109).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
params = models.TextField("Paramètres", blank=True, default="orientation=portrait;marges=10",
                              help_text="clé=valeur;… — orientation (portrait/paysage), marges (mm), police, copies, papier")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
