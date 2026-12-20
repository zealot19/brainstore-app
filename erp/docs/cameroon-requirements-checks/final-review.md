# Independent review and response

20 December 2026 · read-only independent review of `f22fd00..0c5cee2`.

Verdict before corrections: **not ready to merge**, with two Important findings, no confirmed Critical findings and no Minor findings. The reviewer identified strengths in privilege-aware MFA, original-preserving accounting, provider-query confirmation, retained stock evidence and inspection-only imports.

## Findings and single correction pass

1. **Provider-confirmed treasury evidence could be rewritten by replication.** Only the proposed source was checked. A peer could relabel an existing MOBILE_MONEY operation MANUAL and change/delete it. New HTTP regressions observed200 where403 was required for both update and delete. Authorization now rejects upstream mutation whenever either existing or proposed source is MOBILE_MONEY.
2. **Current ownership could authorize another branch's historical snapshot.** After an HR contract moved A→B, a B peer could receive its old A branch/salary payload. A two-branch HTTP pull regression reproduced the leak. Reads now check the historical ownership and foreign keys as well as current scope; snapshot uses the same checks. A further preservation check caught legitimate dependent records being omitted through reverse ownership paths; corrected traversal keeps those scoped dependents available while hiding the old-branch payload and foreign-branch bank reference.

Focused and complete post-fix regression totals are recorded in the verification report after completion. No second reviewer or implementation agent was dispatched.

## Explicit limits retained

- A transfer/grant change requires reconciliation of unsent work, credential revocation, clean scoped reprovisioning and approved sanitization of the previous replica. Later filtering does not erase information legitimately delivered earlier. Destructive synthetic transfer tombstones could erase financial evidence; they are not generated automatically.
- Live MTN onboarding, actual hardware/power/printers, real weak-network/peak performance, production disk encryption/offsite/PITR/RPO/RTO and qualified legal/accounting/training/support/commercial approvals remain external acceptance gates.
- Portable bundles remain inspection-only. An operational destination adapter and full-month business reconciliation are separate work.
- Generated documentation/link validation and full-suite execution belong to the implementing session; the reviewer did not duplicate these running checks.

The reviewer raised no deferred Minor findings. This review is code evidence, not production certification or an instruction to merge/deploy.
