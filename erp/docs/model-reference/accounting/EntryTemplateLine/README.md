# accounting.EntryTemplateLine

One expected debit/credit/balancing flow in an entry template, with allowed account prefixes.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_entrytemplateline`.
- Source: [Declaration](../../../../apps/accounting/models.py#L196).
- Default ordering: `["position"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [template](template.md) | `ForeignKey` | Links this accounting.EntryTemplateLine record to its associated entry template (accounting.EntryTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [position](position.md) | `PositiveSmallIntegerField` | The sequence/order of this child row within its parent, not an employee job position when stored as a number. |
| [side](side.md) | `CharField` | The debit/credit or movement direction selected by the owning accounting/commercial workflow. |
| [required](required.md) | `BooleanField` | Whether this template flow must be provided when an entry is checked against the model. |
| [allowed_accounts](allowed_accounts.md) | `CharField` | Comma-separated ledger account numbers/prefixes accepted by this journal/template flow. This text restricts account selection; it is not a list of Account foreign keys. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [default_amount](default_amount.md) | `BigIntegerField` | The amount proposed when this operation/template is used; an approved transaction can require a different actual amount. |
| [comment](comment.md) | `CharField` | A free-text explanation accompanying this operation or configuration. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [prefixes()](../../../../apps/accounting/models.py#L210).

## Computed properties (not stored fields)

### prefixes

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/accounting/models.py#L210)

```python
def prefixes(self):
        return [p.strip() for p in self.allowed_accounts.split(",") if p.strip()]
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
