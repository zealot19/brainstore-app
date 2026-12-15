# hr.Person

The employee’s personal and administrative dossier, separate from employment contracts and login accounts.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_person`.
- Source: [Declaration](../../../../apps/hr/models.py#L431).
- Default ordering: `["last_name", "first_name"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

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
| [matricule](matricule.md) | `CharField` | The personnel identifier used in HR records and employee-account matching; it differs from the login username. |
| [last_name](last_name.md) | `CharField` | The person’s family name used in identity displays and searches. |
| [first_name](first_name.md) | `CharField` | The person’s given name used in identity displays and searches. |
| [birth_country](birth_country.md) | `CharField` | The country recorded in the employee’s birth identity. |
| [birth_date](birth_date.md) | `DateField` | The person’s date of birth used for identity and age-related context. |
| [birth_place](birth_place.md) | `CharField` | The recorded place of birth used in identity details. |
| [sex](sex.md) | `CharField` | The stored sex category used in the personal dossier and applicable reports/calculation context. |
| [marital_status](marital_status.md) | `CharField` | The employee’s recorded civil/marital status used in the dossier and payroll context. |
| [children_count](children_count.md) | `PositiveSmallIntegerField` | The employee’s declared number of children used in payroll family context; detailed child records are stored separately. |
| [id_card_no](id_card_no.md) | `CharField` | The employee’s national identity-card number. |
| [id_card_issued_at](id_card_issued_at.md) | `CharField` | The issuing location/authority recorded for the employee identity card. |
| [id_card_issued_on](id_card_issued_on.md) | `DateField` | The employee national identity card’s issue date. |
| [id_card_expires_on](id_card_expires_on.md) | `DateField` | The employee national identity card’s expiration date. |
| [passport_no](passport_no.md) | `CharField` | The employee passport number. |
| [passport_expires_on](passport_expires_on.md) | `DateField` | The employee passport’s expiration date. |
| [driving_licence_no](driving_licence_no.md) | `CharField` | The employee dossier’s driving-licence number; operational crew licence identity is stored separately. |
| [driving_licence_expires_on](driving_licence_expires_on.md) | `DateField` | The expiry date of the employee’s driving licence, used for dossier/compliance alerts. |
| [cnps_no](cnps_no.md) | `CharField` | The employee’s social-security registration number. |
| [cnps_registered_on](cnps_registered_on.md) | `DateField` | The employee’s social-security registration date. |
| [cnps_centre](cnps_centre.md) | `CharField` | The social-security registration office recorded in the employee dossier. |
| [bank](bank.md) | `ForeignKey` | The configured payout bank account when this HR record uses bank/cheque/transfer treatment. |
| [bank_account](bank_account.md) | `CharField` | The bank account reference supplied for payment instructions; this text is not a link to the shared treasury ledger. |
| [phone1](phone1.md) | `CharField` | The primary HR contact telephone number. |
| [phone2](phone2.md) | `CharField` | An additional HR contact telephone number. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [address](address.md) | `CharField` | The recorded postal/street address used for contact, documents or operational location. |
| [father_name](father_name.md) | `CharField` | The employee’s father’s name retained in the personal dossier. |
| [mother_name](mother_name.md) | `CharField` | The employee’s mother’s name retained in the personal dossier. |
| [spouse_name](spouse_name.md) | `CharField` | The employee’s spouse’s name retained in the personal dossier. |
| [emergency_contact](emergency_contact.md) | `CharField` | The contact information to use in an employee emergency. |
| [comments](comments.md) | `TextField` | Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_hr_matricule

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_matricule",
  "fields": [
    "company",
    "matricule"
  ],
  "definition": {
    "name": "uniq_hr_matricule",
    "fields": [
      "company",
      "matricule"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/hr/models.py#L470).
- [full_name()](../../../../apps/hr/models.py#L474).
- [age()](../../../../apps/hr/models.py#L477).
- [active_contract()](../../../../apps/hr/models.py#L483).

## Computed properties (not stored fields)

### full_name

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/hr/models.py#L474)

```python
def full_name(self):
        return f"{self.last_name} {self.first_name}"
```

### active_contract

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/hr/models.py#L483)

```python
def active_contract(self):
        return self.contracts.exclude(status="STOPPED").first()
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [hr.Contract.person](../Contract/person.md)
- [hr.Internship.supervisor](../Internship/supervisor.md)
- [hr.PersonChild.person](../PersonChild/person.md)
- [hr.PersonDocument.person](../PersonDocument/person.md)
- [hr.PersonEducation.person](../PersonEducation/person.md)
- [hr.PersonExperience.person](../PersonExperience/person.md)
- [payroll.Payment.person](../../payroll/Payment/person.md)
- [payroll.Payslip.person](../../payroll/Payslip/person.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
