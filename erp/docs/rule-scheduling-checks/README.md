# Effective-dated payroll rule checks — 19 December 2026

The tests use synthetic fixed amounts, not legal tax rates. They cover future/prior selection, bounded overlap rejection, company boundaries, retained run snapshots, reasoned cancellation, audit failure rollback, actual deduction amounts and line version numbers, successor/predecessor windows, baseline editor protection, non-calendar periods and started-version cancellation protection.

The previous payroll flow test expected an immediate formula/parameter edit. It was observed failing under the new preservation policy, then updated to use the authorized scheduling form and retain the baseline. Its invalid formula branch exposed a 200 instead of the expected 422; fixed and verified.

A separate MFA regression confirmed that a rule-editing privilege alone did not require MFA; the corrected policy now requires it. This is separate from payroll execution permissions.

## Browser evidence

Used only the isolated QA database on localhost8783. The shared LAN company data was not modified. After the temporary QA browser session expired, the agent-owned QA factor was reset through the audited console command and re-enrolled through the browser; no secret/QR/recovery-code artifact was captured.

Created a synthetic QA rule with baseline `return p.flat;` and `flat=100`. Through the English scheduling page, programmed version2 with `flat=200` from1January2040 and a reason. The page displayed the retained version/window/author/reason. A read-only engine check returned100 for December2039 and200 for January2040; baseline remained100.

The screenshot shows the scheduled version without secrets. Cancellation was then performed through its reasoned button; the row/version remains as cancelled and the future selection returns100 again. No actual pay run was simulated or validated in the user's shared demo through these browser checks.
