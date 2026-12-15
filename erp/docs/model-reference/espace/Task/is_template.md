# espace.Task.is_template

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks a personal task as a reusable template rather than a scheduled calendar occurrence.

**Model context:** A personal dated calendar task or reusable task template, with completion/reminder state.

## Definition

- Display label: **Tâche prédéfinie**.
- Django type: `BooleanField`.
- Model attribute: `is_template`; stored value attribute: `is_template`.
- Database column: `is_template` in `espace_task`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/espace/models.py#L32).
- ORM reference: [filter()](../../../../apps/espace/forms.py#L31).
- ORM reference: [filter()](../../../../apps/espace/services.py#L38).
- ORM reference: [filter()](../../../../apps/espace/views.py#L58).
- ORM reference: [filter()](../../../../apps/espace/views.py#L265).
- ORM reference: [filter()](../../../../apps/espace/views.py#L275).
- ORM reference: [filter()](../../../../apps/espace/views.py#L276).
- ORM reference: [filter()](../../../../apps/espace/views.py#L277).
- ORM reference: [filter()](../../../../apps/espace/views.py#L296).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_template = models.BooleanField("Tâche prédéfinie", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
