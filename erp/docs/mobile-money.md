# Record a provider-verified Mobile Money treasury receipt

Version 1 — 19 December 2026

## Before you start

Use the central server. Your administrator must approve and enable an MTN Cameroon merchant account linked to an XAF Mobile Money treasury. You need that treasury's manager assignment, branch access and **Mobile Money → Consulter / Demander un paiement** rights. Privileged access requires MFA.

This console records a treasury receipt. It does not automatically allocate the receipt to an existing invoice, ticket or payslip. Do not enter the same confirmed funds again through another payment screen. Keep the provider reference for reconciliation and use your approved allocation procedure. Existing manually recorded Mobile Money modes are not automatically provider-confirmed by this feature.

## Request a receipt

**Goal:** ask the customer's wallet to approve a receipt and retain its reference through outages.

1. Open **Transvia → Treasury → Mobile Money**.
2. Choose **Merchant account**.
3. Enter **Amount in XAF**, for example **5000**.
4. Enter **Payer phone**, for example **237671234567**. Never enter the wallet PIN.
5. Choose **Request a payment** once. Ask the customer to approve on the provider's own interface.
6. Find the request in **Recent requests** and retain its reference.
7. Choose **Verify** if needed. The background reconciler queries MTN using the same reference.

**Result:** **Pending** means no money has been credited locally. **Confirmed** means an authenticated provider status matched the request and one treasury receipt was posted. Only the phone's last four digits appear in the register.

**If something goes wrong:** an uncertain submission or unavailable result stays pending. Verify the reference before using **Resubmit the same reference**. That action preserves the original provider UUID. Do not start a new request merely because the response was delayed. **Needs review** requires the responsible finance operator to investigate the provider reference, amount, currency and local posting. Never resolve a mismatch by recording a second receipt.

## Request a full refund

**Before you start:** you need **Mobile Money → Rembourser**, MFA and an approved, configured MTN Disbursement/refund product. Collection credentials alone cannot refund.

1. Find the confirmed receipt.
2. Enter **Refund reason**.
3. Choose **Request a full refund**.
4. Follow the linked refund reference and verify its final result.

**Result:** the original receipt remains in history. An authenticated successful refund creates one linked expense; the original request becomes **Refunded**. Repeated confirmation cannot debit it again. If local funds have already been spent, the external refund is still recorded and the treasury can become negative; investigate and reconcile the balance.

Partial refunds, automatic invoice/ticket allocation and salary payouts are outside this console. A manual treasury invalidation cannot cancel a provider-verified receipt.

## Configure a merchant account

**Before you start:** an authorized company administrator must have approved merchant onboarding and **Administration → Paramétrage → Modifier**. Have the product-specific credentials in an approved secret channel.

1. Open **Mobile Money → Configure a merchant account**.
2. Enter **Label** and choose the company's **Mobile Money treasury** in XAF.
3. Choose the current or explicitly approved legacy MTN platform according to onboarding.
4. Enter the three **Collection** credentials. Add separate **Refund** credentials only after the Disbursement product is approved.
5. Leave **Enable live requests** off during preparation. Verify merchant ownership, the contract, callback registration and reconciler in an isolated environment first.
6. When authorized to accept real payments, enable live requests and choose **Save**.

**Result:** credentials are encrypted and are never displayed again. Empty credential fields on a later edit retain their current values. An account with requests keeps its original treasury. Other companies' treasuries cannot be selected. New rights are not automatically granted to employee profiles: assign them deliberately.

Orange remains unavailable until its approved merchant API contract and credentials are supplied. Sandbox EUR responses cannot credit the live XAF treasury.

## Operations setup and limits

Apply the treasury migrations, including the catalogue migration. The catalogue adds rights; it does not grant employees new authority. Run the bounded reconciler every minute under the central application's supervisor/environment:

```sh
python manage.py reconcile_mobile_money --company COMPANY_CODE --limit 50
```

Register the approved HTTPS callback URL `/api/mobile-money/mtn/<provider-reference>/` if your merchant contract supports per-request callbacks. The current adapter relies on polling and sends no callback URL automatically; callbacks reaching this endpoint merely bring a check forward and their bodies cannot confirm payments. Polling remains necessary. Configure production network ingress according to provider onboarding.

The worker uses expiring per-intent leases; expired workers cannot post a late response. Provider references and local financial effects have uniqueness guards. Unsent intents, provider configuration and verified receipts are protected against module restore rewind. Use native, encrypted whole-instance backups to recover the complete database and its pending work.

`recovery_status --company COMPANY_CODE --strict` flags requests pending for at least five minutes and all requests needing review. Route monitoring failures to the finance/operations contact. Check the provider's merchant statement and reconcile fees/settlement timing separately.

Automated lifecycle tests use controlled provider boundaries. They do not demonstrate merchant approval, real customer consent, live network delivery, actual provider settlement or successful live refunds. Contract sources and unresolved Orange onboarding are documented in [Provider contracts](mobile-money-provider-contracts.md).
