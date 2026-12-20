# Project report

**Cameroon requirements remediation — 20 December 2026:** scoped replica identities, privileged MFA, immutable posted accounting corrections, recovery-readiness controls, provider-confirmed MTN treasury lifecycle, scheduled payroll rules, privacy-scoped exports, stock conflict review, portable inspection bundles and interrupted checkout recovery are implemented on the working branch. See the [current requirements matrix](erp/docs/cameroon-remediation-status-2026-12-20.md) and [operational acceptance runbook](erp/docs/cameroon-acceptance-runbook.md). Final verification:706 tests passed,4 PostgreSQL-only concurrency cases skipped,0 failures. An independent review found two replication issues that were reproduced and corrected before the final full run. The [final evidence](erp/docs/cameroon-requirements-checks/final/README.md) also records the separate updated LAN preview at port8785. Production acceptance remains pending real merchant, hardware, network/load, recovery and business-owner trials. The shared LAN demo has not been silently restarted or upgraded.

## Reference app comparison: configuration and transport

Report saved: 11 December 2026 (Africa/Douala). Reference inspection: 10 December 2026.

**Recovery checkpoint:** the related [implementation plan](erp/docs/superpowers/plans/2026-12-11-reference-adoption.md) and [progress ledger](erp/docs/superpowers/plans/2026-12-11-reference-adoption-progress.md) were recovered. Implementation had already started, so the tables below are the original comparison baseline, not an up-to-date list of absent features. Recovery validation found **44 passing tests and 3 failures** in baggage entry and the refund error path. Django checks passed and no migration drift was detected. The ledger records what exists, what remains incomplete, and the exact continuation point; this recovery did not change application code.

**Implementation update — 11 December 2026:** continuation and fixes are implemented on `codex/reference-adoption-20261211`. The [current decision matrix](erp/docs/reference-adoption-checks/decisions.md) reconciles every inventory ID and the three accepted forms. [Verification evidence and deployment notes](erp/docs/reference-adoption-checks/README.md) record 473 passing tests, four PostgreSQL-only skips, browser transactions, exports, and physical-printer limitations. The tables below preserve the original comparison; they are not the current backlog.

**HTML document layout update — 13 December 2026:** document-specific properties and HTML/CSS now control actual printed content across 38 document types. The editor includes property insertion, isolated live preview and version history. Browser checks used MOGHAMO QA tickets and an invoice; the complete suite passed 525 tests with four PostgreSQL-only skips. See the [usage guide and evidence](erp/docs/html-document-layouts/README.md).

**Amour Mezam company-week simulation — 13 December 2026:** a separate local QA company with 19 staff and linked HR contracts exercised all five main modules over seven compressed dates (14–20 December). Browser sessions independently confirm all staff on all seven dates. Closing results include 14 arrived trips, 12 delivered parcels, zero cash gaps, 19 paid payslips and five completed backups. Destination baggage access, SQLite concurrent-write errors and a partial payroll accounting import remain documented gaps. No product fixes were made. See the [full company-week report and evidence](erp/docs/amour-mezam-week/README.md).

Reference application: http://localhost:4200, inspected using the supplied administrator account. Credentials are deliberately excluded from this document.

Comparison baseline: the Django ERP in `erp/`, including its models, forms, templates, screens, services, and transport report catalogue.

## Summary

Our ERP already implements most core transport workflows. The principal differences found in the reference application are richer fleet records, configurable business rules, document and printer controls, cashier scheduling, and simpler transaction-entry forms.

This document records the comparison presented in the conversation, plus the subsequent inspection of the ticket-sale, luggage-registration, and parcel-registration forms. It is an inventory of observed differences, not a claim of exhaustive functional coverage or proof that every reference control works.

No reference configuration was saved and no financial transaction was executed for this comparison. Some reference lists were empty; their operational behavior could not be verified. Items based on interface controls describe what the reference exposes, rather than verified end-to-end behavior. Absence in our app was assessed against the inspected source; features outside that scope may need further review.

## 1. Fleet configuration and management

| ID | Reference capability | Gap or difference in our ERP |
| --- | --- | --- |
| F01 | Vehicle brands catalogue, including country of origin | Vehicle brand is free text; there is no managed brand catalogue. |
| F02 | Vehicle models linked to brands | No reusable model records with default specifications. |
| F03 | Model specifications | No transmission, traction, doors, horsepower, or payload-capacity fields in the fleet model. |
| F04 | Configurable vehicle categories | Vehicle categories are fixed choices. |
| F05 | Configurable fuel catalogue | Fleet fuel choices are Diesel and Petrol. The reference also lists hybrid, electric, GPL, and others. |
| F06 | Transmission and traction catalogues | Neither catalogue exists in our fleet configuration. |
| F07 | Vehicle tags | No configurable labels for classifying vehicles. |
| F08 | Configurable regulatory document types | Document types and mandatory-document rules are hardcoded. |
| F09 | Configurable intervention types | No equivalent catalogue for servicing, repairs, oil changes, leasing, etc. Our breakdown register is narrower. A complete maintenance execution workflow was not verified in the reference. |
| F10 | Parking locations | No fleet parking-location register. |
| F11 | Richer vehicle identification | Separate vehicle code, colour, manufacture year, and registration date are missing from our vehicle records. |
| F12 | Vehicle financial information | Catalogue value, purchase value, residual value, and fiscal horsepower are missing. |
| F13 | Separate vehicle revenue shares | Reference vehicle forms have independent percentages for tickets, parcels, and baggage. Ours has one retention percentage. |
| F14 | Configurable crew types | Roles are fixed to Chauffeur, Convoyeur, and Moto boy. The reference supports additional types and identifies whether a type is a driver. |
| F15 | Agency assignment on crew records | Our transport crew records have no agency field. |

Reference screens:

- [Vehicle models](http://localhost:4200/fleet/models)
- [Vehicle categories](http://localhost:4200/fleet-config/vehicle-categories)
- [Document types](http://localhost:4200/fleet-config/document-types)
- [Intervention types](http://localhost:4200/fleet-config/intervention-types)
- [New vehicle](http://localhost:4200/fleet/vehicles?new=1)
- [Parking](http://localhost:4200/fleet/parking)
- [Crew types](http://localhost:4200/voyages-config/crew-member-types)

Baseline: `erp/apps/fleet/models.py`, `erp/apps/fleet/screens.py`.

## 2. Transport rules and configuration

| ID | Reference capability | Gap or difference in our ERP |
| --- | --- | --- |
| T01 | Named time bands with start, end, and display order | Schedules use exact departure/arrival times; there is no reusable time-band catalogue. |
| T02 | Effective dates on service plans | Schedule records have weekdays and status, but no validity start/end dates. |
| T03 | Operational voyage types: Départ, Complément, Additif | No equivalent configurable voyage-type catalogue. These are distinct from one-way/return ticket types. |
| T04 | Multiple loyalty rules with effective dates | One company-wide loyalty configuration is available. |
| T05 | Currency on individual fares | Transport fares are effectively handled in XAF. |
| T06 | Fare validity dates in the editor | Our fare model has validity dates, but the fare editor does not expose them. This is an interface gap. |
| T07 | Parcel/baggage type weight and volume limits | Types have price bounds, but no maximum weight or volume fields. |
| T08 | English label on parcel types | Our type records have one label. |
| T09 | Configurable document-warning window | Our vehicle-document warning window is fixed at 30 days. |
| T10 | Ticket-expiration setting | No equivalent configurable ticket-validity period was found. |
| T11 | Global start/stop delay settings in hours | Automatic trip transitions exist, but not these configurable global delay controls. |
| T12 | Configurable shift duration | No transport cashier-shift duration setting. |
| T13 | Partial parcel withdrawal policy | Our delivery service completes handover as one operation; it has no partial-withdrawal policy or delivered-piece counter. |

Reference screens:

- [Time bands](http://localhost:4200/voyages-config/time-slots)
- [Service plans](http://localhost:4200/voyages-config/service-patterns)
- [Voyage types](http://localhost:4200/voyages-config/voyage-types)
- [Fares](http://localhost:4200/voyages-config/fares)
- [Loyalty rules](http://localhost:4200/voyages-config/loyalty-rules)
- [Parcel types](http://localhost:4200/voyages-config/consignment-types)
- [Transport settings](http://localhost:4200/voyages-config/settings)

Baseline: `erp/apps/transport/models.py`, `erp/apps/transport/forms.py`, `erp/apps/trips/models.py`, `erp/apps/trips/services.py`, `erp/apps/courier/models.py`, `erp/apps/courier/services.py`.

## 3. Printing and document configuration

| ID | Reference capability | Gap or difference in our ERP |
| --- | --- | --- |
| P01 | Printer selection per workstation | No workstation-specific printer preferences or local print-agent integration. |
| P02 | Printer mapping by document type | No direct routing of receipts, labels, and manifests to designated printers. |
| P03 | Form-based ticket designer | Document customization uses templates/source editing rather than a dedicated visual configuration form. |
| P04 | Ticket appearance controls | No dedicated controls for slogan, watermark image, ink/accent/band colours, detachable stub, and reverse side. |
| P05 | Ticket-specific text controls | No simple ticket form for front note, reverse-side conditions, and agency contact list. |
| P06 | Physical paper-size controls | Templates have dimensions and parameters, but lack the dedicated per-document millimetre settings and explicit automatic-height thermal-roll option shown in the reference. |
| P07 | Configurable signature lists | No simple editor for separate trip and parcel/baggage signature blocks. |
| P08 | Global document footer controls | No equivalent simple form for footer text, generated-at timestamp, and page-number toggles. |

QR codes, logos, templates, headers, footers, and printing already exist in our ERP. The differences above concern configuration convenience and printer integration, rather than the complete absence of document generation.

The reference's local print agent was unreachable during inspection. Direct printer output was not demonstrated.

Reference screens:

- [Ticket designer](http://localhost:4200/voyages-config/ticket-template)
- [Workstation printers](http://localhost:4200/voyages-config/workstation-printers)
- [Document configuration](http://localhost:4200/admin/documents)

Baseline: `erp/apps/documents/models.py`, `erp/apps/documents/services.py`, `erp/apps/ticketing/templates/ticketing/ticket_print.html`, `erp/apps/courier/templates/courier/bag_label.html`, `erp/apps/ui/templatetags/ui.py`.

## 4. Treasury and cashier operations

| ID | Reference capability | Gap or difference in our ERP |
| --- | --- | --- |
| C01 | Scheduled cash sessions | No planned opening/closing times or session-planning workflow. Our sessions begin when opened. |
| C02 | Named cash sessions | No configurable session title separate from the generated number. |
| C03 | Configurable cash denominations | Transport counting denominations are hardcoded. |
| C04 | Configurable non-cash value types | Counting choices for vouchers, foreign currency, electronic money, and other values are fixed. |
| C05 | Configurable payment methods | Transport payment modes are fixed choices. |
| C06 | Per-payment-method “requires payment” setting | No configurable equivalent. |
| C07 | Separate refund policies for tickets, parcels, and baggage | Time-based ticket penalties and parcel/baggage refunds exist, but not this three-category policy configuration. |
| C08 | Fixed-amount or percentage refund policy | No equivalent configurable choice across the three categories. |
| C09 | Accounting journal on a cash register | The transport cash-register form exposes a GL account, but no journal mapping. |
| C10 | Explicit negative-balance permission | No equivalent cash-register toggle; our app uses balance/minimum-balance controls. |
| C11 | One refund screen accepting any transport reference | Refunds are exposed through the relevant ticket, baggage, or parcel actions. This is a workflow difference. |
| C12 | Separate home-delivery work queue | Home-delivery address and fees exist within parcel handover, but there is no dedicated “À livrer / Livrées” workspace. |

Reference screens:

- [Cash sessions](http://localhost:4200/treasury/sessions)
- [Cash registers](http://localhost:4200/treasury/registers)
- [Denominations](http://localhost:4200/treasury/denominations)
- [Non-cash value types](http://localhost:4200/treasury/value-types)
- [Payment methods](http://localhost:4200/treasury/payment-methods)
- [Refund policies](http://localhost:4200/treasury/refund-rate)
- [Refund lookup](http://localhost:4200/treasury/refunds)
- [Home delivery](http://localhost:4200/voyages-consignment/livraison)

Baseline: `erp/apps/treasury/models.py`, `erp/apps/treasury/screens.py`, `erp/apps/treasury/services.py`, `erp/apps/courier/services.py`.

## 5. Reporting and administration

| ID | Reference capability | Gap or difference in our ERP |
| --- | --- | --- |
| A01 | Unified transport report launcher | Our reports are separate screens. |
| A02 | PDF, Excel, and CSV format selection | Transport reports expose CSV and printable views; no equivalent XLSX/download-format selector. Actual reference export files were not verified. |
| A03 | Production by agency and month report | No matching dedicated report in our transport report catalogue. |
| A04 | Annual dashboard charts for tickets, baggage, parcels, and clients | Our dashboard uses different metrics and a 14-day revenue/ticket chart. |
| A05 | Central institution-management console | Our company-scoped foundation lacks the equivalent super-admin tenant provisioning and management interface. |
| A06 | Commercial package editor | No equivalent editor combining monthly/yearly prices, user limits, agency limits, and API access. Our module licensing is a different mechanism. |
| A07 | Additional institution metadata | The reference exposes slogan, legal form, CNPS number, VAT number, and postal code beyond our current company settings. |

Reference screens:

- [Reports](http://localhost:4200/reporting/reports)
- [Transport dashboard](http://localhost:4200/voyages/dashboard)
- [Institutions](http://localhost:4200/super-admin/companies)
- [Packages](http://localhost:4200/super-admin/packages)

Baseline: `erp/apps/stats/reports.py`, `erp/apps/stats/views.py`, `erp/apps/core/models.py`, `erp/apps/core/forms.py`, `erp/apps/plateforme/models.py`.

### Unverified administration candidates

The reference also displays subscription management, domain management, and feature flags. These are not counted as verified operational capabilities:

- Subscription and domain pages showed sample-looking content.
- The feature-flag page had no configured entries.
- Their persistence, enforcement, billing, and domain lifecycle behavior were not tested.

## 6. Ticket, luggage, and parcel entry forms

The user explicitly requested the reference's single-form approach after the initial comparison. All three forms were inspected more closely. The proposed layout was accepted in the conversation; product implementation has not been performed as part of this report.

### Ticket sale

Reference: [Vente de billets](http://localhost:4200/voyages-booking/bookings/new).

One full-page form, with all sections visible together:

1. **Voyage:** type, route, destination, fare category, travel date, time band, vehicle/code, and seat number.
2. **Client:** name, telephone, identification type, and identification number.
3. **Paiement:** payment method, the operator's cash register, total payable, and one primary collection/submission action.

The reference labels the page “Un seul formulaire — jusqu'à l'encaissement”. Our current screen instead presents three columns for trip selection, the seat map, and customer/payment entry. The requested change is a compact, vertically arranged form with trip and seat selectors.

Existing reservation permissions, customer lookup, pricing, seat holds, final seat-availability checks, amount received/change, applicable payment reference, and printing controls must remain supported when adapting the layout.

### Luggage registration

Reference: [Ajouter un bagage](http://localhost:4200/voyages-consignment/baggage?new=1).

One compact modal containing:

- Trip and passenger selection.
- Luggage type, weight in kg, quantity, and declared value.
- Description.
- Payment method, tariff, and cash register.
- **Annuler** and **Enregistrer & encaisser** actions.

Our existing luggage form is already a single form, but uses the generic side-sheet layout. The requested difference is the reference's compact modal arrangement and field grouping. The reference's passenger caption includes both “facultatif” and a required marker; this inconsistency should not be copied. Our no-ticket luggage flow needs owner name and telephone. Our baggage model already has a weight field, but the current entry form does not expose it.

### Parcel registration

Reference: [Enregistrer un colis](http://localhost:4200/voyages-consignment/parcels?new=1).

One wide modal containing:

- Departure and arrival points.
- Sender name, telephone, identification type, and identification number.
- Recipient name, telephone, and identification number.
- Parcel type, weight, quantity, and declared value.
- Description and contents alongside one another.
- Payment method, amount, and cash register.
- **Annuler** and **Enregistrer & encaisser** actions.

Our current parcel entry is a four-step wizard: Envoi, Expéditeur, Destinataire, then Colis et paiement. The requested change is to show these fields together in one modal. Existing optional nature, weight-unit support, route validation, pricing, permissions, and transaction rules must be accommodated.

### Shared implementation direction

- One complete form per transaction, with clear grouped rows and one primary submission action.
- Ticket sale remains a page; luggage and parcel creation use wide centered modals.
- Keep required markers, accessible labels, inline errors, and a visible payment total.
- Stack fields on narrow screens and allow vertical scrolling when necessary.
- Default to an eligible operator cash register and enforce existing session/authorization rules.
- Preserve numbering, audit records, loyalty, printing, and transaction boundaries.
- Keep financial edit restrictions after registration.

Detailed layout proposal: [Transport single-form design](erp/docs/superpowers/specs/2026-12-10-transport-single-forms-design.md).

Baseline: `erp/apps/ticketing/templates/ticketing/sale.html`, `erp/apps/ticketing/views.py`, `erp/apps/ticketing/services.py`, `erp/apps/courier/screens.py`, `erp/apps/ui/templates/ui/crud/form.html`.

## 7. Existing capabilities that should not be counted as missing

- Seat-plan editing, routes, stops, fares, schedules, and bulk trip generation.
- Ticket sales, reservations, open returns, cancellations, refunds, and loyalty points.
- Predeparture checks, automatic trip transitions, and transboarding.
- Baggage registration and withdrawal.
- Parcel dispatch, reception, tracking, incidents, and handover.
- Home-delivery address and fee recording within parcel handover.
- Cash opening/closing, denomination counting, discrepancies, and explanation requests.
- Expenses, receipts, and internal transfers.
- Partners, revenue retention, commissions, and route expenses.
- Financial analysis and fiscal reports.
- QR codes, logos, headers, footers, and customizable document templates.

Separate reference navigation entries for reservations, open returns, cancelled tickets, expenses, receipts, or transfers do not by themselves establish that the underlying capability is absent in our app.

## 8. Priorities and remaining verification

The latest user direction makes the three single-form entry screens the immediate UI priority. For the wider feature backlog, the initial recommendation was cashier scheduling and configurable payment/refund rules, followed by printing, richer fleet records, and effective-dated transport rules. Tenant/package administration is a separate product expansion.

Before treating the full inventory as an implementation specification, verify:

- Reference behavior behind empty operational lists, including fleet interventions and cash-session scheduling.
- Persistence and enforcement of configurable rules, validity dates, limits, and refund policies.
- Partial parcel withdrawal across several receipts and handovers.
- Local print-agent behavior and real printer output.
- Generated PDF, XLSX, and CSV files.
- Subscription, domain, and feature-flag functionality beyond their displayed screens.
- Role and agency isolation, concurrency, and financial reconciliation in any adopted workflow.

This report preserves the findings and their limits. It does not assert that every reference feature has been discovered or that every displayed control is operational.
