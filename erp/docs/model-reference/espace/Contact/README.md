# espace.Contact

A public or private address-book entry owned by a user.

[Personal workspace](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `espace_contact`.
- Source: [Declaration](../../../../apps/espace/models.py#L42).
- Default ordering: `["last_name", "first_name"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "up", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [updated_by](updated_by.md) | `ForeignKey` | The most recently recorded modifying user; BaseModel takes it from the current request context when available. |
| [version](version.md) | `PositiveIntegerField` | The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock. |
| [is_deleted](is_deleted.md) | `BooleanField` | Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row. |
| [deleted_at](deleted_at.md) | `DateTimeField` | When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data. |
| [owner](owner.md) | `ForeignKey` | The user owning the contact; public/private scope is evaluated with ownership and company visibility. |
| [scope](scope.md) | `CharField` | Whether the address-book contact is public or private, used with owner/company checks to control visibility. |
| [last_name](last_name.md) | `CharField` | The person’s family name used in identity displays and searches. |
| [first_name](first_name.md) | `CharField` | The person’s given name used in identity displays and searches. |
| [personal_email](personal_email.md) | `EmailField` | A private contact email, separate from the work address used for account matching. |
| [personal_phone](personal_phone.md) | `CharField` | A private contact telephone number. |
| [company_name](company_name.md) | `CharField` | The employer/organization name stored on an address-book contact. |
| [job_title](job_title.md) | `CharField` | The person/contact’s descriptive job title; it does not grant application permissions. |
| [work_email](work_email.md) | `EmailField` | The professional email used for workplace contact and, in relevant account/dossier workflows, employee matching. |
| [work_phone](work_phone.md) | `CharField` | A workplace telephone number used for professional contact. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/espace/models.py#L62).
- [best_email()](../../../../apps/espace/models.py#L66).
- [best_phone()](../../../../apps/espace/models.py#L70).

## Computed properties (not stored fields)

### best_email

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/espace/models.py#L66)

```python
def best_email(self):
        return self.work_email or self.personal_email
```

### best_phone

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/espace/models.py#L70)

```python
def best_phone(self):
        return self.work_phone or self.personal_phone
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
