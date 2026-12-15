# documents.DocumentTemplate.users

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Users explicitly permitted to use this document template. The template selector interprets an empty list as all otherwise-authorized users.

**Model context:** A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.

## Definition

- Display label: **Utilisateurs autorisés (vide = tous)**.
- Django type: `ManyToManyField`.
- Model attribute: `users`; stored value attribute: `users`.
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
- Reverse accessor configuration: `"_documents_documenttemplate_users_+"` (`+` suppresses a reverse accessor).
- Intermediate model: [documents.DocumentTemplate_users](../DocumentTemplate_users/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L31).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
users = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name="+",
                                   verbose_name="Utilisateurs autorisés (vide = tous)")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
