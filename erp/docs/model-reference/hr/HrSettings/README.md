# hr.HrSettings

Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_hrsettings`.
- Source: [Declaration](../../../../apps/hr/models.py#L46).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `OneToOneField` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [matricule_mode](matricule_mode.md) | `CharField` | Selects automatic or manual assignment of employee matricules. |
| [matricule_format](matricule_format.md) | `CharField` | The personnel-number pattern. A {0000}-style block is replaced with the allocated number. |
| [matricule_size](matricule_size.md) | `PositiveSmallIntegerField` | The configured personnel-number digit width, within the declared bounds. |
| [matricule_last](matricule_last.md) | `PositiveIntegerField` | The last personnel number allocated; setup validation prevents lowering it beneath existing matching matricules. |
| [employer_cnps_no](employer_cnps_no.md) | `CharField` | The employer’s social-security registration number used in declaration inputs. |
| [employer_cnps_date](employer_cnps_date.md) | `DateField` | The employer’s social-security registration date. |
| [employer_cnps_centre](employer_cnps_centre.md) | `CharField` | The employer’s social-security registration office used in payroll/declaration metadata. |
| [period_first_day](period_first_day.md) | `PositiveSmallIntegerField` | The day of month from which company payroll periods begin; the service derives period dates from it. |
| [cnps_ceiling](cnps_ceiling.md) | `PositiveIntegerField` | The configured maximum social-security contribution base in XAF; it is not a statement that this default is the current legal ceiling. |
| [thirteenth_month](thirteenth_month.md) | `BooleanField` | The company setting enabling the configured thirteenth-month payroll treatment. |
| [auto_base_salary](auto_base_salary.md) | `BooleanField` | Requests use of the configured salary-grid base-salary defaults in the HR/payroll workflow. |
| [use_salary_grid](use_salary_grid.md) | `BooleanField` | Enables salary-category minimum checks; below-minimum contracts/changes are blocked by the relevant HR checks. |
| [ot_rate_holiday](ot_rate_holiday.md) | `DecimalField` | The configured overtime increment percentage for registered non-working/public-holiday days. |
| [ot_rate_sunday](ot_rate_sunday.md) | `DecimalField` | The configured overtime increment percentage for Sundays. |
| [ot_rate_night](ot_rate_night.md) | `DecimalField` | The configured overtime increment percentage for hours classified as night work. |
| [night_range](night_range.md) | `CharField` | The configured night-time interval, written as HHhMM-HHhMM, used by relevant HR/overtime logic. |
| [leave_ref_month](leave_ref_month.md) | `PositiveSmallIntegerField` | The reference month used by the company annual-leave policy. |
| [leave_days_per_month](leave_days_per_month.md) | `DecimalField` | The configured/accruing leave entitlement in days per month for the company/contract. |
| [leave_enjoy_after_months](leave_enjoy_after_months.md) | `PositiveSmallIntegerField` | The configured employment duration in months before annual-leave enjoyment is eligible. |
| [leave_allowance_pct](leave_allowance_pct.md) | `DecimalField` | The percentage used to value the employee’s leave allowance under the configured calculation method. |
| [leave_allowance_method](leave_allowance_method.md) | `CharField` | Chooses current-salary valuation or the average SALCONGE base from closed payslips over the reference history; the implemented average method falls back to current salary when history is absent. |
| [report_absences](report_absences.md) | `BooleanField` | Controls whether absences appear in the configured attendance report. |
| [report_leaves](report_leaves.md) | `BooleanField` | Controls whether leave appear in the configured attendance report. |
| [report_missions](report_missions.md) | `BooleanField` | Controls whether missions appear in the configured attendance report. |
| [report_trainings](report_trainings.md) | `BooleanField` | Controls whether training appear in the configured attendance report. |
| [report_holidays](report_holidays.md) | `BooleanField` | Controls whether registered non-working days appear in the configured attendance report. |
| [notif_contract_end_days](notif_contract_end_days.md) | `PositiveSmallIntegerField` | The configured warning lead time in days for contract-end alerts. |
| [notif_trial_end_days](notif_trial_end_days.md) | `PositiveSmallIntegerField` | The configured warning lead time in days for trial-period end alerts. |
| [notif_birthday_days](notif_birthday_days.md) | `PositiveSmallIntegerField` | The configured warning lead time in days for birthday alerts. |
| [notif_doc_expiry_days](notif_doc_expiry_days.md) | `PositiveSmallIntegerField` | The configured warning lead time in days for personnel-document expiry alerts. |
| [notif_leave_start_days](notif_leave_start_days.md) | `PositiveSmallIntegerField` | The configured warning lead time in days for leave-start alerts. |
| [notif_retirement_months](notif_retirement_months.md) | `PositiveSmallIntegerField` | The configured warning lead time in months for retirement alerts. |
| [notif_step_days](notif_step_days.md) | `PositiveSmallIntegerField` | The configured warning lead time in days for grade/step advancement alerts. |
| [step_delay_years](step_delay_years.md) | `PositiveSmallIntegerField` | The configured interval between personnel-grade/step advancement alerts in years. |
| [retirement_age](retirement_age.md) | `PositiveSmallIntegerField` | The configured age threshold used by retirement-related HR alerts/context; it is a business setting, not a certification of law. |
| [loan_max_ratio](loan_max_ratio.md) | `DecimalField` | The configured fraction of base salary used to limit loan/payroll recovery. This is a ratio, for example 0.3333, rather than a percentage input of 33.33. |
| [internship_max_months](internship_max_months.md) | `PositiveSmallIntegerField` | The configured maximum internship duration in months. |
| [disciplinary_max_days](disciplinary_max_days.md) | `PositiveSmallIntegerField` | The configured maximum duration of disciplinary suspension in days. |
| [sod_payroll_payment](sod_payroll_payment.md) | `BooleanField` | Separates payroll approval from disbursement approval: the user who validated a month’s payslips cannot validate their payroll payment when this control applies. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [hr.HrSettingsVersion.settings](../HrSettingsVersion/settings.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
