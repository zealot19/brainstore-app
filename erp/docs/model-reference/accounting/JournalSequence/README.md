# accounting.JournalSequence

The last validated voucher number for one journal/year, separate from entry identity.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_journalsequence`.
- Source: [Declaration](../../../../apps/accounting/models.py#L159).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [journal](journal.md) | `ForeignKey` | The accounting journal used by this account/entry/import, including its manager, type and account-prefix controls. |
| [year](year.md) | `PositiveSmallIntegerField` | The reference year used to select/group this exercise, period, numbering sequence or qualification. |
| [last_number](last_number.md) | `PositiveIntegerField` | The last voucher number allocated by this journal/year sequence. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

Unique-together groups: `[["journal", "year"]]`.


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
