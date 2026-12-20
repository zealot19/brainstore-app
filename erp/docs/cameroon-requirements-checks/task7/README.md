# Portability, stock conflict and interrupted checkout evidence

20 December 2026. Isolated `readiness_settings` SQLite copy on localhost:8783; shared LAN demo untouched. Agent-owned MFA factor re-enrolled after its old browser session expired; no secrets or recovery codes retained in this report.

- Browser: add AM-FILTRE x1 and received 20,000 XAF, wait for server save, reload; cart and payment input returned.
- Existing test desks had closed days; checkout correctly refused them. Created isolated QA-RECOVERY cash desk instead of reopening existing days.
- Browser checkout created INV-010 / UUID `6f10eb3b-9dd1-44e7-a087-affa4a1ea66a`. Reload displayed the same number and ticket link, locked the completed checkout and left explicit New sale available. Screenshot: `pos-recovered.png`.
- Backend tests verify unchanged request replay returns the same invoice/change and produces one stock/cash/receipt/session effect; changed payload is rejected; another cashier's recovery lookup reveals no completion; audit failure rolls back everything.
- Browser stock review displayed the synthetic held stock-lot attempt, its reference and scoped evidence/reconciliation controls. Explicit simulated reconciliation rejected the synthetic attempt with an audit reason. It is not a witnessed physical inventory trial.
- Browser portability page rendered its module/branch/page/cursor controls and inspection form. Server returned200 ZIP responses, but the browser automation's download event timed out; no browser download/upload roundtrip is claimed. Django HTTP/service tests validate complete ZIP roundtrip, attachment bytes/link integrity, encrypted retained copy and idempotent inspection-only import.
- No real merchant requests, branch WAN outage, hardware power cut, load acceptance or physical printing were performed here.

Run logs are temporary under `/private/tmp/cameroon-task7-*`; final acceptance report records current totals after all regressions and independent review.

Follow-up: the automation also timed out while setting the inspection upload file despite resolving the file input. Treat browser file-transfer automation as unverified; seven portability service/HTTP cases passed. This limitation is recorded separately from successful browser cart/checkout/stock-review actions. New-page EN labels and42 translation regressions were checked after adding translations; full language parity is still a separate acceptance gate.

The updated QA copy is also running on LAN port8785 (HTTP200 login checked from the host), without restarting the older shared8784 demo. The temporary agent-owned admin authenticator was reset through the audited console command so the owner can enroll their own factor. No shared-demo financial records were migrated or changed.
