# Mobile Money provider contracts

Contract review date: 19 December 2026. Implementation is disabled until the company's merchant onboarding, credentials and reconciliation procedure are approved. Automated responses are controlled test doubles, not real payment confirmations.

## MTN

Primary provider documentation reviewed:

- [Authentication, stable reference and asynchronous requests](https://momodeveloper.mtn.com/content/html_widgets/mfpcy.html).
- [Request-to-pay and polling/callback behavior](https://momodeveloper.mtn.com/content/html_widgets/7f0h8.html).
- [Provider product/use-case catalogue, including separate disbursement refunds](https://momodeveloper.mtn.com/content/html_widgets/v98wn.html).
- [MTN-hosted production platform migration notices](https://momodevelopercommunity.mtn.com/product-updates).
- [Cameroon environment/currency and operator error handling](https://momodeveloper.mtn.com/content/html_widgets/ohu47.html).
- [MTN-hosted production configuration table](https://momodevelopercommunity.mtn.com/how-to-59/momo-api-production-configuration-101).

The current migration notices identify `https://momoapi.momo.africa` and new portal-generated user ID/credential-token authentication. The legacy official `https://proxy.momoapi.mtn.com` host remains an explicit configuration option for merchants whose onboarding still requires it. Confirm the actual merchant account's generation and approved endpoint before enabling it. Arbitrary hosts and HTTP redirects are rejected.

Requests use the product-specific subscription key, bearer access token, `X-Target-Environment`, and a durable UUID v4 `X-Reference-Id`. The new production token endpoint also requires the target environment. MTN Cameroon uses `mtncameroon` and XAF. MTN's sandbox uses `sandbox` and EUR; a sandbox response must never credit a live XAF treasury.

Collection uses `POST /collection/v1_0/requesttopay` and `GET /collection/v1_0/requesttopay/{reference}`. An accepted or duplicate submission remains pending. A timeout, missing callback, HTTP error or status not found does not establish failure. Keep the same reference and reconcile; do not generate a second charge to make uncertainty disappear.

A callback is a prompt to query the authenticated provider status, not authority to post money. Require matching amount, currency, external reference and payer identity before posting a collection. Retain provider financial identity for reconciliation. One provider reference must produce one local effect even after duplicate callbacks or retries.

Refunds belong to a separate approved Disbursement product: `POST /disbursement/v1_0/refund` references the original request via `referenceIdToRefund`; query `GET /disbursement/v1_0/refund/{refundReference}` before marking the refund confirmed. Separate subscription/credentials and funding/merchant approvals are required. Confirm the exact V1 schema with the merchant account's current contract before live use. Partial refunds and generic salary payouts require their own reviewed workflow; they must not be simulated as collection success.

## Orange

The [official Orange overview](https://developer.orange.com/apis/om-webpay/) and [Orange Cameroon merchant onboarding page](https://www.orange.cm/fr/om-partenaires/partenaire-webpayment.html) confirm Cameroon availability and restricted merchant onboarding. The exact approved transaction/status/notification/refund contract is not available in the supplied repository or public overview. An unofficial client library is insufficient evidence for enabling live money movement.

Keep Orange disabled until the merchant supplies approved documentation and sandbox access. Do not invent callback signatures or assume MTN semantics apply. Never collect a customer's wallet PIN in the ERP; follow the provider's approved authorization interface.
