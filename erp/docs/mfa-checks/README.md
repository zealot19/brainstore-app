# MFA verification — 18 December 2026

- Focused tests cover privileged password gating, RFC 6238 vector, enrollment/recovery display, encrypted factor and pending secret, TOTP/recovery-code replay prevention, expired password proof, failure-budget preservation across password retries, late role elevation, financial approver protection, audit-code redaction, console recovery and factor exclusion from replication.
- The IAM/sync/audit regression run passed after introducing MFA. A subsequent focused MFA/i18n run passed all 59 cases, including two new English action labels and pending-MFA language/catalog routing.
- System checks report no issues and model-state checks report no missing migrations. The new MFA and peer migrations applied to the isolated Amour Mezam demo database.
- Browser on the freshly started demo at `127.0.0.1:8782`: password led to enrollment; a TOTP computed locally from the displayed test setup key enabled the factor; ten recovery codes appeared once; Continue opened the dashboard. A subsequent password login requested the existing factor, and an invalid code was rejected with a translated 400. Pending enrollment could switch French/English/French and sign out after correcting the guarded language routes.
- The temporary demo authenticator was removed using the audited local recovery command. The demo account is ready for its owner to enroll their own device. No QR key or recovery code is included in this evidence.

The tests simulate an authenticator using the standard algorithm; they do not certify a particular physical phone/app. Production rollout still requires supervised enrollment, accurate clocks, protected encryption keys and a documented lost-device procedure.
