# core.Branch

A shared company branch/site used to scope users, operations and reports across modules.

[Pilotis / shared foundation](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `core_branch`.
- Source: [Declaration](../../../../apps/core/models.py#L118).
- Default ordering: `["code"]`.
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
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [country_code](country_code.md) | `CharField` | A stored country code used to classify the address/jurisdiction in the configured choice list. |
| [city](city.md) | `CharField` | The city associated with this company/person/site; it supplies location and printed address information. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [address](address.md) | `TextField` | The recorded postal/street address used for contact, documents or operational location. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [site](site.md) | `ForeignKey` | The replication site associated with this business branch, linking operational scope with instance synchronization topology. |
| [analytic_code](analytic_code.md) | `CharField` | A branch’s analytic/reporting code shared with accounting context; it is not the branch UUID. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_branch_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_branch_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_branch_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/core/models.py#L140).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.Account.branch](../../accounting/Account/branch.md)
- [accounting.Entry.branch](../../accounting/Entry/branch.md)
- [accounting.EntryTemplate.branch](../../accounting/EntryTemplate/branch.md)
- [accounting.ImportBatch.branch](../../accounting/ImportBatch/branch.md)
- [accounting.Journal.branch](../../accounting/Journal/branch.md)
- [business.Document.branch](../../business/Document/branch.md)
- [business.Operation.branch](../../business/Operation/branch.md)
- [business.Partner.branch](../../business/Partner/branch.md)
- [business.SalesRep.branch](../../business/SalesRep/branch.md)
- [business.Settlement.branch](../../business/Settlement/branch.md)
- [business.Warehouse.branch](../../business/Warehouse/branch.md)
- [courier.Baggage.branch](../../courier/Baggage/branch.md)
- [courier.Parcel.branch](../../courier/Parcel/branch.md)
- [courier.ParcelEvent.branch](../../courier/ParcelEvent/branch.md)
- [documents.DocumentTemplate.branch](../../documents/DocumentTemplate/branch.md)
- [fleet.CrewMember.branch](../../fleet/CrewMember/branch.md)
- [fleet.ParkingLocation.branch](../../fleet/ParkingLocation/branch.md)
- [fleet.Partner.branch](../../fleet/Partner/branch.md)
- [hr.Contract.branch](../../hr/Contract/branch.md)
- [hr.ExternalStaff.branch](../../hr/ExternalStaff/branch.md)
- [hr.Internship.branch](../../hr/Internship/branch.md)
- [hr.Transfer.branch](../../hr/Transfer/branch.md)
- [iam.User.default_branch](../../iam/User/default_branch.md)
- [iam.User.branches](../../iam/User/branches.md)
- [iam.UserSession.branch](../../iam/UserSession/branch.md)
- [iam.User_branches.branch](../../iam/User_branches/branch.md)
- [payroll.Payslip.branch](../../payroll/Payslip/branch.md)
- [sync.AgencyPresence.agency](../../sync/AgencyPresence/agency.md)
- [sync.OnlineBookingJob.agency](../../sync/OnlineBookingJob/agency.md)
- [sync.SyncBatch.branch](../../sync/SyncBatch/branch.md)
- [sync.SyncConflict.branch](../../sync/SyncConflict/branch.md)
- [sync.SyncPeer.branch](../../sync/SyncPeer/branch.md)
- [ticketing.Ticket.branch](../../ticketing/Ticket/branch.md)
- [transport.Station.branch](../../transport/Station/branch.md)
- [treasury.Treasury.branch](../../treasury/Treasury/branch.md)
- [trips.Trip.branch](../../trips/Trip/branch.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
