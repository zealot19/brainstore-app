# core.Company

A tenant company. It is the root used to separate one company’s records from another’s.

[Pilotis / shared foundation](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `core_company`.
- Source: [Declaration](../../../../apps/core/models.py#L22).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [is_active](is_active.md) | `BooleanField` | Whether this account/reference is enabled. Disabling it is different from deleting historical records. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/core/models.py#L33).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.Account.company](../../accounting/Account/company.md)
- [accounting.AccountingSettings.company](../../accounting/AccountingSettings/company.md)
- [accounting.Entry.company](../../accounting/Entry/company.md)
- [accounting.EntryTemplate.company](../../accounting/EntryTemplate/company.md)
- [accounting.FiscalYear.company](../../accounting/FiscalYear/company.md)
- [accounting.ImportBatch.company](../../accounting/ImportBatch/company.md)
- [accounting.ImportSource.company](../../accounting/ImportSource/company.md)
- [accounting.Journal.company](../../accounting/Journal/company.md)
- [audit.AuditEvent.company](../../audit/AuditEvent/company.md)
- [audit.AuditTrigger.company](../../audit/AuditTrigger/company.md)
- [business.Article.company](../../business/Article/company.md)
- [business.BankStatement.company](../../business/BankStatement/company.md)
- [business.BizSettings.company](../../business/BizSettings/company.md)
- [business.CashCount.company](../../business/CashCount/company.md)
- [business.Document.company](../../business/Document/company.md)
- [business.Family.company](../../business/Family/company.md)
- [business.Numbering.company](../../business/Numbering/company.md)
- [business.Operation.company](../../business/Operation/company.md)
- [business.OperationNature.company](../../business/OperationNature/company.md)
- [business.Packaging.company](../../business/Packaging/company.md)
- [business.Partner.company](../../business/Partner/company.md)
- [business.PosCheckout.company](../../business/PosCheckout/company.md)
- [business.PosSession.company](../../business/PosSession/company.md)
- [business.Promotion.company](../../business/Promotion/company.md)
- [business.SalesRep.company](../../business/SalesRep/company.md)
- [business.Settlement.company](../../business/Settlement/company.md)
- [business.StockCount.company](../../business/StockCount/company.md)
- [business.StockLot.company](../../business/StockLot/company.md)
- [business.StockMove.company](../../business/StockMove/company.md)
- [business.Transformation.company](../../business/Transformation/company.md)
- [business.Unit.company](../../business/Unit/company.md)
- [business.Warehouse.company](../../business/Warehouse/company.md)
- [core.Attachment.company](../Attachment/company.md)
- [core.BaseModel.company](../BaseModel/company.md)
- [core.Branch.company](../Branch/company.md)
- [core.CompanySettings.company](../CompanySettings/company.md)
- [core.Currency.company](../Currency/company.md)
- [core.Draft.company](../Draft/company.md)
- [core.Notification.company](../Notification/company.md)
- [core.NumberSequence.company](../NumberSequence/company.md)
- [courier.Baggage.company](../../courier/Baggage/company.md)
- [courier.Parcel.company](../../courier/Parcel/company.md)
- [dataio.ImportRoutine.company](../../dataio/ImportRoutine/company.md)
- [dataio.PortabilityArchive.company](../../dataio/PortabilityArchive/company.md)
- [documents.DocumentTemplate.company](../../documents/DocumentTemplate/company.md)
- [documents.PrintSettings.company](../../documents/PrintSettings/company.md)
- [espace.Contact.company](../../espace/Contact/company.md)
- [espace.Task.company](../../espace/Task/company.md)
- [espace.UserPreference.company](../../espace/UserPreference/company.md)
- [fleet.Breakdown.company](../../fleet/Breakdown/company.md)
- [fleet.Catalog.company](../../fleet/Catalog/company.md)
- [fleet.CrewMember.company](../../fleet/CrewMember/company.md)
- [fleet.CrewType.company](../../fleet/CrewType/company.md)
- [fleet.DocumentType.company](../../fleet/DocumentType/company.md)
- [fleet.FleetSettings.company](../../fleet/FleetSettings/company.md)
- [fleet.FuelType.company](../../fleet/FuelType/company.md)
- [fleet.Intervention.company](../../fleet/Intervention/company.md)
- [fleet.InterventionType.company](../../fleet/InterventionType/company.md)
- [fleet.ParkingLocation.company](../../fleet/ParkingLocation/company.md)
- [fleet.Partner.company](../../fleet/Partner/company.md)
- [fleet.ScopedFleetModel.company](../../fleet/ScopedFleetModel/company.md)
- [fleet.TractionType.company](../../fleet/TractionType/company.md)
- [fleet.TransmissionType.company](../../fleet/TransmissionType/company.md)
- [fleet.Vehicle.company](../../fleet/Vehicle/company.md)
- [fleet.VehicleBrand.company](../../fleet/VehicleBrand/company.md)
- [fleet.VehicleCategory.company](../../fleet/VehicleCategory/company.md)
- [fleet.VehicleDocument.company](../../fleet/VehicleDocument/company.md)
- [fleet.VehicleModel.company](../../fleet/VehicleModel/company.md)
- [fleet.VehicleTag.company](../../fleet/VehicleTag/company.md)
- [hr.Absence.company](../../hr/Absence/company.md)
- [hr.Allowance.company](../../hr/Allowance/company.md)
- [hr.CareerMove.company](../../hr/CareerMove/company.md)
- [hr.Contract.company](../../hr/Contract/company.md)
- [hr.ContractType.company](../../hr/ContractType/company.md)
- [hr.Deduction.company](../../hr/Deduction/company.md)
- [hr.Department.company](../../hr/Department/company.md)
- [hr.ExpenseType.company](../../hr/ExpenseType/company.md)
- [hr.ExternalStaff.company](../../hr/ExternalStaff/company.md)
- [hr.Grade.company](../../hr/Grade/company.md)
- [hr.Holiday.company](../../hr/Holiday/company.md)
- [hr.HrSettings.company](../../hr/HrSettings/company.md)
- [hr.Internship.company](../../hr/Internship/company.md)
- [hr.LeavePermission.company](../../hr/LeavePermission/company.md)
- [hr.LeaveRequest.company](../../hr/LeaveRequest/company.md)
- [hr.Mission.company](../../hr/Mission/company.md)
- [hr.Partner.company](../../hr/Partner/company.md)
- [hr.Person.company](../../hr/Person/company.md)
- [hr.Position.company](../../hr/Position/company.md)
- [hr.Rule.company](../../hr/Rule/company.md)
- [hr.SalaryBase.company](../../hr/SalaryBase/company.md)
- [hr.SalaryCategory.company](../../hr/SalaryCategory/company.md)
- [hr.Scale.company](../../hr/Scale/company.md)
- [hr.Suspension.company](../../hr/Suspension/company.md)
- [hr.Training.company](../../hr/Training/company.md)
- [hr.Transfer.company](../../hr/Transfer/company.md)
- [hr.WorkSchedule.company](../../hr/WorkSchedule/company.md)
- [iam.Profile.company](../../iam/Profile/company.md)
- [iam.User.company](../../iam/User/company.md)
- [messagerie.InternalMessage.company](../../messagerie/InternalMessage/company.md)
- [messagerie.MailAccount.company](../../messagerie/MailAccount/company.md)
- [messagerie.MailServer.company](../../messagerie/MailServer/company.md)
- [payroll.DipeDeclaration.company](../../payroll/DipeDeclaration/company.md)
- [payroll.Loan.company](../../payroll/Loan/company.md)
- [payroll.PayItemAssignment.company](../../payroll/PayItemAssignment/company.md)
- [payroll.PayPeriod.company](../../payroll/PayPeriod/company.md)
- [payroll.Payment.company](../../payroll/Payment/company.md)
- [payroll.Payslip.company](../../payroll/Payslip/company.md)
- [plateforme.BackgroundJob.company](../../plateforme/BackgroundJob/company.md)
- [plateforme.Backup.company](../../plateforme/Backup/company.md)
- [plateforme.InstalledModule.company](../../plateforme/InstalledModule/company.md)
- [plateforme.InstitutionCommercialProfile.company](../../plateforme/InstitutionCommercialProfile/company.md)
- [plateforme.MaintenanceRun.company](../../plateforme/MaintenanceRun/company.md)
- [plateforme.ModuleUpdateJob.company](../../plateforme/ModuleUpdateJob/company.md)
- [sms.SmsAccount.company](../../sms/SmsAccount/company.md)
- [sms.SmsCampaign.company](../../sms/SmsCampaign/company.md)
- [sms.SmsList.company](../../sms/SmsList/company.md)
- [sms.SmsMessage.company](../../sms/SmsMessage/company.md)
- [sms.SmsTemplate.company](../../sms/SmsTemplate/company.md)
- [sync.Site.company](../../sync/Site/company.md)
- [sync.SyncBatch.company](../../sync/SyncBatch/company.md)
- [sync.SyncConflict.company](../../sync/SyncConflict/company.md)
- [sync.SyncCursor.company](../../sync/SyncCursor/company.md)
- [sync.SyncPeer.company](../../sync/SyncPeer/company.md)
- [ticketing.Customer.company](../../ticketing/Customer/company.md)
- [ticketing.Ticket.company](../../ticketing/Ticket/company.md)
- [transport.DatedRule.company](../../transport/DatedRule/company.md)
- [transport.Fare.company](../../transport/Fare/company.md)
- [transport.FareClass.company](../../transport/FareClass/company.md)
- [transport.LoyaltyRule.company](../../transport/LoyaltyRule/company.md)
- [transport.OperationType.company](../../transport/OperationType/company.md)
- [transport.ParcelNature.company](../../transport/ParcelNature/company.md)
- [transport.ParcelType.company](../../transport/ParcelType/company.md)
- [transport.Route.company](../../transport/Route/company.md)
- [transport.SeatMap.company](../../transport/SeatMap/company.md)
- [transport.Settings.company](../../transport/Settings/company.md)
- [transport.Station.company](../../transport/Station/company.md)
- [transport.TimeBand.company](../../transport/TimeBand/company.md)
- [transport.VoyageType.company](../../transport/VoyageType/company.md)
- [treasury.CashSession.company](../../treasury/CashSession/company.md)
- [treasury.Denomination.company](../../treasury/Denomination/company.md)
- [treasury.ExplanationRequest.company](../../treasury/ExplanationRequest/company.md)
- [treasury.MobileMoneyAccount.company](../../treasury/MobileMoneyAccount/company.md)
- [treasury.MobileMoneyIntent.company](../../treasury/MobileMoneyIntent/company.md)
- [treasury.Operation.company](../../treasury/Operation/company.md)
- [treasury.Payment.company](../../treasury/Payment/company.md)
- [treasury.PaymentMethod.company](../../treasury/PaymentMethod/company.md)
- [treasury.RefundPolicy.company](../../treasury/RefundPolicy/company.md)
- [treasury.Treasury.company](../../treasury/Treasury/company.md)
- [treasury.TreasurySettings.company](../../treasury/TreasurySettings/company.md)
- [treasury.ValueType.company](../../treasury/ValueType/company.md)
- [trips.CommissionRule.company](../../trips/CommissionRule/company.md)
- [trips.RoadFeeRule.company](../../trips/RoadFeeRule/company.md)
- [trips.RuleCriteria.company](../../trips/RuleCriteria/company.md)
- [trips.ScheduleSlot.company](../../trips/ScheduleSlot/company.md)
- [trips.Trip.company](../../trips/Trip/company.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
