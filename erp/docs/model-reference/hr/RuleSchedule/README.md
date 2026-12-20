# hr.RuleSchedule

Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_ruleschedule`.
- Source: [Declaration](../../../../apps/hr/models.py#L822).
- Default ordering: `["effective_from", "created_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [rule](rule.md) | `ForeignKey` | Links this hr.RuleSchedule record to its associated rule (hr.Rule). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [version](version.md) | `OneToOneField` | Immutable RuleVersion holding the exact source and parameters selected by this effective-date overlay. |
| [supersedes](supersedes.md) | `ForeignKey` | Earlier open-ended schedule closed by this successor. Cancelling the latest future successor reopens that predecessor. |
| [effective_from](effective_from.md) | `DateField` | First eligible payroll period start date, future-only when scheduling; not the current calculation date. |
| [effective_until](effective_until.md) | `DateField` | Last eligible payroll period start date, inclusive; empty means open-ended. |
| [active](active.md) | `BooleanField` | Whether the selected version is enabled during this window; an inactive overlay deliberately disables it. |
| [status](status.md) | `CharField` | SCHEDULED participates in selection; CANCELLED retains evidence without selecting the version. |
| [reason](reason.md) | `CharField` | Required explanation for scheduling the future rule version. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [cancelled_at](cancelled_at.md) | `DateTimeField` | When the trip cancellation was recorded. |
| [cancelled_by](cancelled_by.md) | `ForeignKey` | Links this hr.RuleSchedule record to its associated Utilisateur (iam.User). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [cancellation_reason](cancellation_reason.md) | `CharField` | Required explanation retained when an eligible future schedule is cancelled. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### hr_rule_schedule_dates

```json
{
  "type": "CheckConstraint",
  "name": "hr_rule_schedule_dates",
  "fields": [],
  "definition": {
    "name": "hr_rule_schedule_dates",
    "condition": "(OR: ('effective_until__isnull', True), ('effective_until__gte', F(effective_from)))"
  }
}
```

### uniq_hr_rule_schedule_start

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_hr_rule_schedule_start",
  "fields": [
    "rule",
    "effective_from"
  ],
  "definition": {
    "name": "uniq_hr_rule_schedule_start",
    "fields": [
      "rule",
      "effective_from"
    ],
    "condition": "(AND: ('status', 'SCHEDULED'))"
  }
}
```


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [hr.RuleSchedule.supersedes](supersedes.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
