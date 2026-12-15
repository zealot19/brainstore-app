# contenttypes.ContentType

Django’s registry identifying a model by application label and model name.

[Django framework / model registry](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `django_content_type`.
- Source: [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L134).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `AutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [app_label](app_label.md) | `CharField` | Django application identifier used with the model name to locate a framework content type. |
| [model](model.md) | `CharField` | Django’s lower-case model identifier paired with app_label in ContentType. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

Unique-together groups: `[["app_label", "model"]]`.


## Declared model methods

- [__str__()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L145).
- [name()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L149).
- [app_labeled_name()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L156).
- [model_class()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L165): Return the model class for this type of content..
- [get_object_for_this_type()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L172): Return an object of this type for the keyword arguments given..
- [get_all_objects_for_this_type()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L181): Return all objects of this type for the keyword arguments given..
- [natural_key()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L187).

## Computed properties (not stored fields)

### name

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L149)

```python
def name(self):
        model = self.model_class()
        if not model:
            return self.model
        return str(model._meta.verbose_name)
```

### app_labeled_name

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L156)

```python
def app_labeled_name(self):
        model = self.model_class()
        if not model:
            return self.model
        return "%s | %s" % (
            model._meta.app_config.verbose_name,
            model._meta.verbose_name,
        )
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [auth.Permission.content_type](../../auth/Permission/content_type.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
