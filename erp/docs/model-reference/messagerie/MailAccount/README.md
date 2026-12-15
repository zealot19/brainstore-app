# messagerie.MailAccount

A user/system mailbox connection, with encrypted credentials and synchronization/test state.

[Pilotis / mail and internal messages](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `messagerie_mailaccount`.
- Source: [Declaration](../../../../apps/messagerie/models.py#L43).
- Default ordering: `["email"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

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
| [user](user.md) | `ForeignKey` | The user to whom this mailbox configuration belongs. |
| [server](server.md) | `ForeignKey` | Links this messagerie.MailAccount record to its associated Serveur de messagerie (messagerie.MailServer). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [login](login.md) | `CharField` | The mailbox login identity supplied to the configured mail server; it may differ from the email address. |
| [password_enc](password_enc.md) | `BinaryField` | The encrypted mailbox credential used by incoming/outgoing mail clients. It must be decrypted only by the authorized connection service, never copied as plaintext into documentation. |
| [is_active](is_active.md) | `BooleanField` | Whether this account/reference is enabled. Disabling it is different from deleting historical records. |
| [is_system](is_system.md) | `BooleanField` | Marks a seeded or application-owned reference that normal management flows may protect from deletion or alteration. |
| [last_sync_at](last_sync_at.md) | `DateTimeField` | When the mailbox/site last recorded successful synchronization; model context identifies which synchronization service. |
| [last_uid](last_uid.md) | `BigIntegerField` | The latest remote mailbox UID cursor recorded for incremental message synchronization. |
| [last_test_at](last_test_at.md) | `DateTimeField` | When the mail connection was last tested. |
| [last_error](last_error.md) | `TextField` | The most recently recorded service/connection/worker error. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_mail_account

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_mail_account",
  "fields": [
    "company",
    "email"
  ],
  "definition": {
    "name": "uniq_mail_account",
    "fields": [
      "company",
      "email"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/messagerie/models.py#L64).
- [status()](../../../../apps/messagerie/models.py#L68).
- [set_password()](../../../../apps/messagerie/models.py#L71).
- [get_password()](../../../../apps/messagerie/models.py#L74).

## Computed properties (not stored fields)

### status

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/messagerie/models.py#L68)

```python
def status(self):
        return self.ACTIVE if self.is_active else self.INACTIVE
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [messagerie.MailMessage.account](../MailMessage/account.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
