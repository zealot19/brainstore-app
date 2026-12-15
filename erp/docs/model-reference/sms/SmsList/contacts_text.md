# sms.SmsList.contacts_text

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Manual recipient entries, one per line in the accepted name/telephone format, used for a manual SMS distribution list.

**Model context:** A dynamic or manually entered recipient list and its population filters.

## Definition

- Display label: **Contacts (manuelle)**.
- Django type: `TextField`.
- Model attribute: `contacts_text`; stored value attribute: `contacts_text`.
- Database column: `contacts_text` in `sms_smslist`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source help text:** Un contact par ligne : Nom ; téléphone

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L79).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
contacts_text = models.TextField("Contacts (manuelle)", blank=True, help_text="Un contact par ligne : Nom ; téléphone")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
