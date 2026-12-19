# Export and accounting branch boundaries

Routine CSV exports now verify the actor's active account, company, export permission and target-specific authority inside the export service. The HTTP route is no longer the only guard. Branch exports from a restricted account contain assigned branches only. Contact exports include public company contacts and the requesting user's private contacts; an administrator's routine export does not include another user's private address book.

Accounting reports and CSV downloads use the same assigned-branch filter as their form. An omitted branch defaults to an assigned branch for restricted users; it cannot mean the entire company. Explicit out-of-scope or unknown branches are denied. Restricted users can generate one assigned branch's report at a time. Company-wide reporting still requires existing all-branches authority.

Accounting dashboard balances, counts, alerts and monthly entry aggregates also use that branch scope. These changes do not grant new privileges. Export creation is audited with the actual actor; audit failure prevents the export response from being returned.

Verification: new cross-company/private-contact/branch-export/report-parameter/dashboard regressions were observed failing before the changes and passed afterwards. The broader import/export/accounting test suite passed with its PostgreSQL-only locking case skipped on SQLite.
