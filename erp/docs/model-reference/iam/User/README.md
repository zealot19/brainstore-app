# iam.User

An individual application account, with identity, authentication state, branch access and assigned profiles.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_user`.
- Source: [Declaration](../../../../apps/iam/models.py#L147).
- Default ordering: `["employee_no"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [password](password.md) | `CharField` | Django’s salted encoded password hash, managed through set_password/check_password. It is not a plaintext/recoverable password. |
| [last_login](last_login.md) | `DateTimeField` | Django’s authentication last-login timestamp; the app also maintains its own login-tracking fields. |
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [updated_by](updated_by.md) | `ForeignKey` | The most recently recorded modifying user; BaseModel takes it from the current request context when available. |
| [version](version.md) | `PositiveIntegerField` | The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock. |
| [is_deleted](is_deleted.md) | `BooleanField` | Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row. |
| [deleted_at](deleted_at.md) | `DateTimeField` | When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data. |
| [title](title.md) | `CharField` | The person’s civility/honorific code, such as Monsieur/Madame. It is not a job title or message title. |
| [last_name](last_name.md) | `CharField` | The person’s family name used in identity displays and searches. |
| [first_name](first_name.md) | `CharField` | The person’s given name used in identity displays and searches. |
| [employee_no](employee_no.md) | `CharField` | The HR employee number used to associate the login account with its personnel dossier, separate from username. |
| [person_id](person_id.md) | `UUIDField` | An optional raw HR Person UUID used by self-service employee matching. This is not a ForeignKey; matching also considers employee_no or a unique work_email when the explicit link is absent. |
| [job_title](job_title.md) | `CharField` | The person/contact’s descriptive job title; it does not grant application permissions. |
| [birth_date](birth_date.md) | `DateField` | The person’s date of birth used for identity and age-related context. |
| [birth_place](birth_place.md) | `CharField` | The recorded place of birth used in identity details. |
| [work_email](work_email.md) | `EmailField` | The professional email used for workplace contact and, in relevant account/dossier workflows, employee matching. |
| [work_phone](work_phone.md) | `CharField` | A workplace telephone number used for professional contact. |
| [personal_email](personal_email.md) | `EmailField` | A private contact email, separate from the work address used for account matching. |
| [personal_phone](personal_phone.md) | `CharField` | A private contact telephone number. |
| [address](address.md) | `TextField` | The recorded postal/street address used for contact, documents or operational location. |
| [is_superuser](is_superuser.md) | `BooleanField` | The account’s application-wide superuser flag. Platform-operator authority is still a separate explicit instance-local grant. |
| [username](username.md) | `CharField` | The unique application login identifier used by authentication; work email can be an alternative through the configured backend. |
| [must_change_password](must_change_password.md) | `BooleanField` | Requires the user to replace the password through the account-change flow before continuing normal work. |
| [password_changed_at](password_changed_at.md) | `DateTimeField` | When the account password was last replaced, used by password-age policy. |
| [default_branch](default_branch.md) | `ForeignKey` | The branch proposed as the user’s principal working agency; access still depends on the account’s allowed branches and permissions. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [lock_reason](lock_reason.md) | `TextField` | The recorded explanation for the account’s locked state. |
| [failed_logins](failed_logins.md) | `PositiveSmallIntegerField` | The account’s consecutive/recorded authentication-failure counter used by the locking policy. |
| [last_login_at](last_login_at.md) | `DateTimeField` | The application’s recorded latest successful login timestamp. |
| [language](language.md) | `CharField` | The user’s interface language preference; it is separate from company printed-document language. |
| [timezone](timezone.md) | `CharField` | The configured time zone used to interpret/display local dates and times; timestamps remain timezone-aware under the application settings. |
| [preferred_module](preferred_module.md) | `CharField` | The user’s preferred landing module code; it does not independently grant module access. |
| [email_signature](email_signature.md) | `TextField` | The user’s stored signature appended by relevant mail composition flows. |
| [avatar](avatar.md) | `ImageField` | The user’s stored profile image. |
| [branches](branches.md) | `ManyToManyField` | The additional company branches assigned to the user for branch-scoped access. |
| [profiles](profiles.md) | `ManyToManyField` | The company access profiles assigned to the user; their module/function/privilege memberships contribute to effective permissions. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/iam/models.py#L201).
- [is_platform_operator()](../../../../apps/iam/models.py#L205).
- [is_active()](../../../../apps/iam/models.py#L213).
- [is_staff()](../../../../apps/iam/models.py#L217).
- [full_name()](../../../../apps/iam/models.py#L221).
- [initials()](../../../../apps/iam/models.py#L225).
- [title_label()](../../../../apps/iam/models.py#L230).
- [has_priv()](../../../../apps/iam/models.py#L233).
- [has_perm()](../../../../apps/iam/models.py#L238).
- [has_module_perms()](../../../../apps/iam/models.py#L241).

## Computed properties (not stored fields)

### is_platform_operator

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L205)

```python
def is_platform_operator(self):
        # Local deployment authority, deliberately absent from synchronized user fields.
        from apps.plateforme.models import PlatformOperatorGrant
        return self.is_active and self.company.is_active and PlatformOperatorGrant.objects.filter(
            user_id=self.pk, credential_fingerprint=PlatformOperatorGrant.fingerprint(self)).exists()
```

### is_active

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L213)

```python
def is_active(self):
        return self.status == self.ACTIVE and not self.is_deleted
```

### is_staff

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L217)

```python
def is_staff(self):
        return self.is_superuser
```

### full_name

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L221)

```python
def full_name(self):
        return f"{self.last_name} {self.first_name}".strip()
```

### initials

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L225)

```python
def initials(self):
        parts = [p for p in self.full_name.split() if p][:2]
        return "".join(p[0] for p in parts).upper() or self.username[:2].upper()
```

### title_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L230)

```python
def title_label(self):
        return dict(self.TITLES).get(self.title, "")
```

### is_anonymous

Always return False. This is a way of comparing User objects to
anonymous users.

[Implementation](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L78)

```python
def is_anonymous(self):
        """
        Always return False. This is a way of comparing User objects to
        anonymous users.
        """
        return False
```

### is_authenticated

Always return True. This is a way to tell if the user has been
authenticated in templates.

[Implementation](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L86)

```python
def is_authenticated(self):
        """
        Always return True. This is a way to tell if the user has been
        authenticated in templates.
        """
        return True
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.Account.created_by](../../accounting/Account/created_by.md)
- [accounting.Account.updated_by](../../accounting/Account/updated_by.md)
- [accounting.AccountingSettingsVersion.user](../../accounting/AccountingSettingsVersion/user.md)
- [accounting.Entry.created_by](../../accounting/Entry/created_by.md)
- [accounting.Entry.updated_by](../../accounting/Entry/updated_by.md)
- [accounting.Entry.validated_by](../../accounting/Entry/validated_by.md)
- [accounting.EntryTemplate.created_by](../../accounting/EntryTemplate/created_by.md)
- [accounting.EntryTemplate.updated_by](../../accounting/EntryTemplate/updated_by.md)
- [accounting.EntryTemplate.managers](../../accounting/EntryTemplate/managers.md)
- [accounting.EntryTemplate_managers.user](../../accounting/EntryTemplate_managers/user.md)
- [accounting.FiscalYear.created_by](../../accounting/FiscalYear/created_by.md)
- [accounting.FiscalYear.updated_by](../../accounting/FiscalYear/updated_by.md)
- [accounting.FiscalYear.closed_by](../../accounting/FiscalYear/closed_by.md)
- [accounting.ImportBatch.created_by](../../accounting/ImportBatch/created_by.md)
- [accounting.ImportBatch.updated_by](../../accounting/ImportBatch/updated_by.md)
- [accounting.ImportSource.created_by](../../accounting/ImportSource/created_by.md)
- [accounting.ImportSource.updated_by](../../accounting/ImportSource/updated_by.md)
- [accounting.Journal.created_by](../../accounting/Journal/created_by.md)
- [accounting.Journal.updated_by](../../accounting/Journal/updated_by.md)
- [accounting.Journal.managers](../../accounting/Journal/managers.md)
- [accounting.Journal_managers.user](../../accounting/Journal_managers/user.md)
- [audit.AuditEvent.user](../../audit/AuditEvent/user.md)
- [audit.AuditTrigger.created_by](../../audit/AuditTrigger/created_by.md)
- [audit.AuditTrigger.updated_by](../../audit/AuditTrigger/updated_by.md)
- [business.Article.created_by](../../business/Article/created_by.md)
- [business.Article.updated_by](../../business/Article/updated_by.md)
- [business.BankStatement.created_by](../../business/BankStatement/created_by.md)
- [business.BankStatementLine.matched_by](../../business/BankStatementLine/matched_by.md)
- [business.BizSettingsVersion.user](../../business/BizSettingsVersion/user.md)
- [business.CashCount.user](../../business/CashCount/user.md)
- [business.ContractEvent.user](../../business/ContractEvent/user.md)
- [business.Document.created_by](../../business/Document/created_by.md)
- [business.Document.updated_by](../../business/Document/updated_by.md)
- [business.Family.created_by](../../business/Family/created_by.md)
- [business.Family.updated_by](../../business/Family/updated_by.md)
- [business.Operation.created_by](../../business/Operation/created_by.md)
- [business.Operation.updated_by](../../business/Operation/updated_by.md)
- [business.OperationNature.created_by](../../business/OperationNature/created_by.md)
- [business.OperationNature.updated_by](../../business/OperationNature/updated_by.md)
- [business.Packaging.created_by](../../business/Packaging/created_by.md)
- [business.Packaging.updated_by](../../business/Packaging/updated_by.md)
- [business.Partner.created_by](../../business/Partner/created_by.md)
- [business.Partner.updated_by](../../business/Partner/updated_by.md)
- [business.Partner.managers](../../business/Partner/managers.md)
- [business.Partner_managers.user](../../business/Partner_managers/user.md)
- [business.PosCheckout.user](../../business/PosCheckout/user.md)
- [business.PosSession.opened_by](../../business/PosSession/opened_by.md)
- [business.PosSession.closed_by](../../business/PosSession/closed_by.md)
- [business.Promotion.created_by](../../business/Promotion/created_by.md)
- [business.Promotion.updated_by](../../business/Promotion/updated_by.md)
- [business.SalesRep.created_by](../../business/SalesRep/created_by.md)
- [business.SalesRep.updated_by](../../business/SalesRep/updated_by.md)
- [business.SalesRep.user](../../business/SalesRep/user.md)
- [business.Settlement.created_by](../../business/Settlement/created_by.md)
- [business.Settlement.updated_by](../../business/Settlement/updated_by.md)
- [business.StockCount.user](../../business/StockCount/user.md)
- [business.StockMove.user](../../business/StockMove/user.md)
- [business.Transformation.user](../../business/Transformation/user.md)
- [business.Unit.created_by](../../business/Unit/created_by.md)
- [business.Unit.updated_by](../../business/Unit/updated_by.md)
- [business.Warehouse.created_by](../../business/Warehouse/created_by.md)
- [business.Warehouse.updated_by](../../business/Warehouse/updated_by.md)
- [business.Warehouse.keeper](../../business/Warehouse/keeper.md)
- [business.Warehouse.managers](../../business/Warehouse/managers.md)
- [business.Warehouse_managers.user](../../business/Warehouse_managers/user.md)
- [core.Attachment.uploaded_by](../../core/Attachment/uploaded_by.md)
- [core.BaseModel.created_by](../../core/BaseModel/created_by.md)
- [core.BaseModel.updated_by](../../core/BaseModel/updated_by.md)
- [core.Branch.created_by](../../core/Branch/created_by.md)
- [core.Branch.updated_by](../../core/Branch/updated_by.md)
- [core.CompanySettingsVersion.user](../../core/CompanySettingsVersion/user.md)
- [core.Currency.created_by](../../core/Currency/created_by.md)
- [core.Currency.updated_by](../../core/Currency/updated_by.md)
- [core.Draft.user](../../core/Draft/user.md)
- [core.ExchangeRate.user](../../core/ExchangeRate/user.md)
- [core.Notification.user](../../core/Notification/user.md)
- [courier.Baggage.created_by](../../courier/Baggage/created_by.md)
- [courier.Baggage.updated_by](../../courier/Baggage/updated_by.md)
- [courier.Parcel.created_by](../../courier/Parcel/created_by.md)
- [courier.Parcel.updated_by](../../courier/Parcel/updated_by.md)
- [courier.ParcelEvent.user](../../courier/ParcelEvent/user.md)
- [courier.ParcelHandover.user](../../courier/ParcelHandover/user.md)
- [dataio.ExportJob.user](../../dataio/ExportJob/user.md)
- [dataio.ImportJob.user](../../dataio/ImportJob/user.md)
- [dataio.ImportRoutine.created_by](../../dataio/ImportRoutine/created_by.md)
- [dataio.ImportRoutine.updated_by](../../dataio/ImportRoutine/updated_by.md)
- [dataio.PortabilityArchive.created_by](../../dataio/PortabilityArchive/created_by.md)
- [documents.DocumentTemplate.created_by](../../documents/DocumentTemplate/created_by.md)
- [documents.DocumentTemplate.updated_by](../../documents/DocumentTemplate/updated_by.md)
- [documents.DocumentTemplate.users](../../documents/DocumentTemplate/users.md)
- [documents.DocumentTemplateVersion.user](../../documents/DocumentTemplateVersion/user.md)
- [documents.DocumentTemplate_users.user](../../documents/DocumentTemplate_users/user.md)
- [espace.Contact.created_by](../../espace/Contact/created_by.md)
- [espace.Contact.updated_by](../../espace/Contact/updated_by.md)
- [espace.Contact.owner](../../espace/Contact/owner.md)
- [espace.Task.created_by](../../espace/Task/created_by.md)
- [espace.Task.updated_by](../../espace/Task/updated_by.md)
- [espace.Task.user](../../espace/Task/user.md)
- [espace.UserPreference.created_by](../../espace/UserPreference/created_by.md)
- [espace.UserPreference.updated_by](../../espace/UserPreference/updated_by.md)
- [espace.UserPreference.user](../../espace/UserPreference/user.md)
- [fleet.Breakdown.created_by](../../fleet/Breakdown/created_by.md)
- [fleet.Breakdown.updated_by](../../fleet/Breakdown/updated_by.md)
- [fleet.Catalog.created_by](../../fleet/Catalog/created_by.md)
- [fleet.Catalog.updated_by](../../fleet/Catalog/updated_by.md)
- [fleet.CrewMember.created_by](../../fleet/CrewMember/created_by.md)
- [fleet.CrewMember.updated_by](../../fleet/CrewMember/updated_by.md)
- [fleet.CrewType.created_by](../../fleet/CrewType/created_by.md)
- [fleet.CrewType.updated_by](../../fleet/CrewType/updated_by.md)
- [fleet.DocumentType.created_by](../../fleet/DocumentType/created_by.md)
- [fleet.DocumentType.updated_by](../../fleet/DocumentType/updated_by.md)
- [fleet.FleetSettings.created_by](../../fleet/FleetSettings/created_by.md)
- [fleet.FleetSettings.updated_by](../../fleet/FleetSettings/updated_by.md)
- [fleet.FuelType.created_by](../../fleet/FuelType/created_by.md)
- [fleet.FuelType.updated_by](../../fleet/FuelType/updated_by.md)
- [fleet.Intervention.created_by](../../fleet/Intervention/created_by.md)
- [fleet.Intervention.updated_by](../../fleet/Intervention/updated_by.md)
- [fleet.InterventionType.created_by](../../fleet/InterventionType/created_by.md)
- [fleet.InterventionType.updated_by](../../fleet/InterventionType/updated_by.md)
- [fleet.ParkingLocation.created_by](../../fleet/ParkingLocation/created_by.md)
- [fleet.ParkingLocation.updated_by](../../fleet/ParkingLocation/updated_by.md)
- [fleet.Partner.created_by](../../fleet/Partner/created_by.md)
- [fleet.Partner.updated_by](../../fleet/Partner/updated_by.md)
- [fleet.ScopedFleetModel.created_by](../../fleet/ScopedFleetModel/created_by.md)
- [fleet.ScopedFleetModel.updated_by](../../fleet/ScopedFleetModel/updated_by.md)
- [fleet.TractionType.created_by](../../fleet/TractionType/created_by.md)
- [fleet.TractionType.updated_by](../../fleet/TractionType/updated_by.md)
- [fleet.TransmissionType.created_by](../../fleet/TransmissionType/created_by.md)
- [fleet.TransmissionType.updated_by](../../fleet/TransmissionType/updated_by.md)
- [fleet.Vehicle.created_by](../../fleet/Vehicle/created_by.md)
- [fleet.Vehicle.updated_by](../../fleet/Vehicle/updated_by.md)
- [fleet.VehicleBrand.created_by](../../fleet/VehicleBrand/created_by.md)
- [fleet.VehicleBrand.updated_by](../../fleet/VehicleBrand/updated_by.md)
- [fleet.VehicleCategory.created_by](../../fleet/VehicleCategory/created_by.md)
- [fleet.VehicleCategory.updated_by](../../fleet/VehicleCategory/updated_by.md)
- [fleet.VehicleDocument.created_by](../../fleet/VehicleDocument/created_by.md)
- [fleet.VehicleDocument.updated_by](../../fleet/VehicleDocument/updated_by.md)
- [fleet.VehicleModel.created_by](../../fleet/VehicleModel/created_by.md)
- [fleet.VehicleModel.updated_by](../../fleet/VehicleModel/updated_by.md)
- [fleet.VehicleTag.created_by](../../fleet/VehicleTag/created_by.md)
- [fleet.VehicleTag.updated_by](../../fleet/VehicleTag/updated_by.md)
- [hr.Absence.created_by](../../hr/Absence/created_by.md)
- [hr.Absence.updated_by](../../hr/Absence/updated_by.md)
- [hr.Allowance.created_by](../../hr/Allowance/created_by.md)
- [hr.Allowance.updated_by](../../hr/Allowance/updated_by.md)
- [hr.CareerMove.created_by](../../hr/CareerMove/created_by.md)
- [hr.CareerMove.updated_by](../../hr/CareerMove/updated_by.md)
- [hr.Contract.created_by](../../hr/Contract/created_by.md)
- [hr.Contract.updated_by](../../hr/Contract/updated_by.md)
- [hr.ContractType.created_by](../../hr/ContractType/created_by.md)
- [hr.ContractType.updated_by](../../hr/ContractType/updated_by.md)
- [hr.Deduction.created_by](../../hr/Deduction/created_by.md)
- [hr.Deduction.updated_by](../../hr/Deduction/updated_by.md)
- [hr.Department.created_by](../../hr/Department/created_by.md)
- [hr.Department.updated_by](../../hr/Department/updated_by.md)
- [hr.ExpenseType.created_by](../../hr/ExpenseType/created_by.md)
- [hr.ExpenseType.updated_by](../../hr/ExpenseType/updated_by.md)
- [hr.ExternalStaff.created_by](../../hr/ExternalStaff/created_by.md)
- [hr.ExternalStaff.updated_by](../../hr/ExternalStaff/updated_by.md)
- [hr.Grade.created_by](../../hr/Grade/created_by.md)
- [hr.Grade.updated_by](../../hr/Grade/updated_by.md)
- [hr.Holiday.created_by](../../hr/Holiday/created_by.md)
- [hr.Holiday.updated_by](../../hr/Holiday/updated_by.md)
- [hr.HrSettingsVersion.user](../../hr/HrSettingsVersion/user.md)
- [hr.Internship.created_by](../../hr/Internship/created_by.md)
- [hr.Internship.updated_by](../../hr/Internship/updated_by.md)
- [hr.LeavePermission.created_by](../../hr/LeavePermission/created_by.md)
- [hr.LeavePermission.updated_by](../../hr/LeavePermission/updated_by.md)
- [hr.LeaveRequest.created_by](../../hr/LeaveRequest/created_by.md)
- [hr.LeaveRequest.updated_by](../../hr/LeaveRequest/updated_by.md)
- [hr.Mission.created_by](../../hr/Mission/created_by.md)
- [hr.Mission.updated_by](../../hr/Mission/updated_by.md)
- [hr.Partner.created_by](../../hr/Partner/created_by.md)
- [hr.Partner.updated_by](../../hr/Partner/updated_by.md)
- [hr.Person.created_by](../../hr/Person/created_by.md)
- [hr.Person.updated_by](../../hr/Person/updated_by.md)
- [hr.PersonDocument.uploaded_by](../../hr/PersonDocument/uploaded_by.md)
- [hr.Position.created_by](../../hr/Position/created_by.md)
- [hr.Position.updated_by](../../hr/Position/updated_by.md)
- [hr.Rule.created_by](../../hr/Rule/created_by.md)
- [hr.Rule.updated_by](../../hr/Rule/updated_by.md)
- [hr.RuleSchedule.created_by](../../hr/RuleSchedule/created_by.md)
- [hr.RuleSchedule.cancelled_by](../../hr/RuleSchedule/cancelled_by.md)
- [hr.RuleVersion.created_by](../../hr/RuleVersion/created_by.md)
- [hr.SalaryBase.created_by](../../hr/SalaryBase/created_by.md)
- [hr.SalaryBase.updated_by](../../hr/SalaryBase/updated_by.md)
- [hr.SalaryCategory.created_by](../../hr/SalaryCategory/created_by.md)
- [hr.SalaryCategory.updated_by](../../hr/SalaryCategory/updated_by.md)
- [hr.Scale.created_by](../../hr/Scale/created_by.md)
- [hr.Scale.updated_by](../../hr/Scale/updated_by.md)
- [hr.Suspension.created_by](../../hr/Suspension/created_by.md)
- [hr.Suspension.updated_by](../../hr/Suspension/updated_by.md)
- [hr.Training.created_by](../../hr/Training/created_by.md)
- [hr.Training.updated_by](../../hr/Training/updated_by.md)
- [hr.Transfer.created_by](../../hr/Transfer/created_by.md)
- [hr.Transfer.updated_by](../../hr/Transfer/updated_by.md)
- [hr.WorkSchedule.created_by](../../hr/WorkSchedule/created_by.md)
- [hr.WorkSchedule.updated_by](../../hr/WorkSchedule/updated_by.md)
- [iam.MfaDevice.user](../MfaDevice/user.md)
- [iam.PasswordHistory.user](../PasswordHistory/user.md)
- [iam.PasswordResetToken.user](../PasswordResetToken/user.md)
- [iam.Profile.created_by](../Profile/created_by.md)
- [iam.Profile.updated_by](../Profile/updated_by.md)
- [iam.User.created_by](created_by.md)
- [iam.User.updated_by](updated_by.md)
- [iam.UserSession.user](../UserSession/user.md)
- [iam.User_branches.user](../User_branches/user.md)
- [iam.User_profiles.user](../User_profiles/user.md)
- [messagerie.InternalMessage.sender](../../messagerie/InternalMessage/sender.md)
- [messagerie.InternalRecipient.user](../../messagerie/InternalRecipient/user.md)
- [messagerie.MailAccount.created_by](../../messagerie/MailAccount/created_by.md)
- [messagerie.MailAccount.updated_by](../../messagerie/MailAccount/updated_by.md)
- [messagerie.MailAccount.user](../../messagerie/MailAccount/user.md)
- [messagerie.MailServer.created_by](../../messagerie/MailServer/created_by.md)
- [messagerie.MailServer.updated_by](../../messagerie/MailServer/updated_by.md)
- [payroll.DipeDeclaration.generated_by](../../payroll/DipeDeclaration/generated_by.md)
- [payroll.Loan.created_by](../../payroll/Loan/created_by.md)
- [payroll.Loan.updated_by](../../payroll/Loan/updated_by.md)
- [payroll.PayItemAssignment.created_by](../../payroll/PayItemAssignment/created_by.md)
- [payroll.PayItemAssignment.updated_by](../../payroll/PayItemAssignment/updated_by.md)
- [payroll.PayPeriod.closed_by](../../payroll/PayPeriod/closed_by.md)
- [payroll.PayRun.user](../../payroll/PayRun/user.md)
- [payroll.Payment.created_by](../../payroll/Payment/created_by.md)
- [payroll.Payment.updated_by](../../payroll/Payment/updated_by.md)
- [payroll.Payslip.validated_by](../../payroll/Payslip/validated_by.md)
- [plateforme.BackgroundJob.created_by](../../plateforme/BackgroundJob/created_by.md)
- [plateforme.Backup.restored_by](../../plateforme/Backup/restored_by.md)
- [plateforme.Backup.created_by](../../plateforme/Backup/created_by.md)
- [plateforme.InstalledModule.created_by](../../plateforme/InstalledModule/created_by.md)
- [plateforme.InstalledModule.updated_by](../../plateforme/InstalledModule/updated_by.md)
- [plateforme.MaintenanceRun.user](../../plateforme/MaintenanceRun/user.md)
- [plateforme.ModuleUpdateJob.user](../../plateforme/ModuleUpdateJob/user.md)
- [plateforme.PlatformOperatorGrant.user](../../plateforme/PlatformOperatorGrant/user.md)
- [sms.SmsCampaign.user](../../sms/SmsCampaign/user.md)
- [sms.SmsList.created_by](../../sms/SmsList/created_by.md)
- [sms.SmsList.updated_by](../../sms/SmsList/updated_by.md)
- [sms.SmsTemplate.created_by](../../sms/SmsTemplate/created_by.md)
- [sms.SmsTemplate.updated_by](../../sms/SmsTemplate/updated_by.md)
- [sms.SmsTopup.user](../../sms/SmsTopup/user.md)
- [sync.SyncBatch.user](../../sync/SyncBatch/user.md)
- [sync.SyncConflict.resolved_by](../../sync/SyncConflict/resolved_by.md)
- [ticketing.Customer.created_by](../../ticketing/Customer/created_by.md)
- [ticketing.Customer.updated_by](../../ticketing/Customer/updated_by.md)
- [ticketing.LoyaltyMove.user](../../ticketing/LoyaltyMove/user.md)
- [ticketing.SeatHold.user](../../ticketing/SeatHold/user.md)
- [ticketing.Ticket.created_by](../../ticketing/Ticket/created_by.md)
- [ticketing.Ticket.updated_by](../../ticketing/Ticket/updated_by.md)
- [transport.DatedRule.created_by](../../transport/DatedRule/created_by.md)
- [transport.DatedRule.updated_by](../../transport/DatedRule/updated_by.md)
- [transport.Fare.created_by](../../transport/Fare/created_by.md)
- [transport.Fare.updated_by](../../transport/Fare/updated_by.md)
- [transport.FareClass.created_by](../../transport/FareClass/created_by.md)
- [transport.FareClass.updated_by](../../transport/FareClass/updated_by.md)
- [transport.LoyaltyRule.created_by](../../transport/LoyaltyRule/created_by.md)
- [transport.LoyaltyRule.updated_by](../../transport/LoyaltyRule/updated_by.md)
- [transport.OperationType.created_by](../../transport/OperationType/created_by.md)
- [transport.OperationType.updated_by](../../transport/OperationType/updated_by.md)
- [transport.ParcelNature.created_by](../../transport/ParcelNature/created_by.md)
- [transport.ParcelNature.updated_by](../../transport/ParcelNature/updated_by.md)
- [transport.ParcelType.created_by](../../transport/ParcelType/created_by.md)
- [transport.ParcelType.updated_by](../../transport/ParcelType/updated_by.md)
- [transport.Route.created_by](../../transport/Route/created_by.md)
- [transport.Route.updated_by](../../transport/Route/updated_by.md)
- [transport.SeatMap.created_by](../../transport/SeatMap/created_by.md)
- [transport.SeatMap.updated_by](../../transport/SeatMap/updated_by.md)
- [transport.Station.created_by](../../transport/Station/created_by.md)
- [transport.Station.updated_by](../../transport/Station/updated_by.md)
- [transport.TimeBand.created_by](../../transport/TimeBand/created_by.md)
- [transport.TimeBand.updated_by](../../transport/TimeBand/updated_by.md)
- [transport.VoyageType.created_by](../../transport/VoyageType/created_by.md)
- [transport.VoyageType.updated_by](../../transport/VoyageType/updated_by.md)
- [treasury.CashSession.created_by](../../treasury/CashSession/created_by.md)
- [treasury.CashSession.updated_by](../../treasury/CashSession/updated_by.md)
- [treasury.CashSession.cashier](../../treasury/CashSession/cashier.md)
- [treasury.CashSession.settled_by](../../treasury/CashSession/settled_by.md)
- [treasury.Denomination.created_by](../../treasury/Denomination/created_by.md)
- [treasury.Denomination.updated_by](../../treasury/Denomination/updated_by.md)
- [treasury.ExplanationRequest.created_by](../../treasury/ExplanationRequest/created_by.md)
- [treasury.ExplanationRequest.updated_by](../../treasury/ExplanationRequest/updated_by.md)
- [treasury.ExplanationRequest.addressed_to](../../treasury/ExplanationRequest/addressed_to.md)
- [treasury.MobileMoneyAccount.created_by](../../treasury/MobileMoneyAccount/created_by.md)
- [treasury.MobileMoneyAccount.updated_by](../../treasury/MobileMoneyAccount/updated_by.md)
- [treasury.MobileMoneyIntent.created_by](../../treasury/MobileMoneyIntent/created_by.md)
- [treasury.Operation.created_by](../../treasury/Operation/created_by.md)
- [treasury.Operation.updated_by](../../treasury/Operation/updated_by.md)
- [treasury.Operation.validated_by](../../treasury/Operation/validated_by.md)
- [treasury.Payment.user](../../treasury/Payment/user.md)
- [treasury.PaymentMethod.created_by](../../treasury/PaymentMethod/created_by.md)
- [treasury.PaymentMethod.updated_by](../../treasury/PaymentMethod/updated_by.md)
- [treasury.RefundPolicy.created_by](../../treasury/RefundPolicy/created_by.md)
- [treasury.RefundPolicy.updated_by](../../treasury/RefundPolicy/updated_by.md)
- [treasury.Treasury.created_by](../../treasury/Treasury/created_by.md)
- [treasury.Treasury.updated_by](../../treasury/Treasury/updated_by.md)
- [treasury.Treasury.managers](../../treasury/Treasury/managers.md)
- [treasury.TreasurySettings.created_by](../../treasury/TreasurySettings/created_by.md)
- [treasury.TreasurySettings.updated_by](../../treasury/TreasurySettings/updated_by.md)
- [treasury.Treasury_managers.user](../../treasury/Treasury_managers/user.md)
- [treasury.ValueType.created_by](../../treasury/ValueType/created_by.md)
- [treasury.ValueType.updated_by](../../treasury/ValueType/updated_by.md)
- [trips.CommissionRule.created_by](../../trips/CommissionRule/created_by.md)
- [trips.CommissionRule.updated_by](../../trips/CommissionRule/updated_by.md)
- [trips.PredepartureCheck.checked_by](../../trips/PredepartureCheck/checked_by.md)
- [trips.RoadFeeRule.created_by](../../trips/RoadFeeRule/created_by.md)
- [trips.RoadFeeRule.updated_by](../../trips/RoadFeeRule/updated_by.md)
- [trips.RuleCriteria.created_by](../../trips/RuleCriteria/created_by.md)
- [trips.RuleCriteria.updated_by](../../trips/RuleCriteria/updated_by.md)
- [trips.ScheduleSlot.created_by](../../trips/ScheduleSlot/created_by.md)
- [trips.ScheduleSlot.updated_by](../../trips/ScheduleSlot/updated_by.md)
- [trips.Trip.created_by](../../trips/Trip/created_by.md)
- [trips.Trip.updated_by](../../trips/Trip/updated_by.md)
- [trips.TripEvent.user](../../trips/TripEvent/user.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
