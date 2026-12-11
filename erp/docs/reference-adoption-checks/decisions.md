# Project report — current decisions

11 December 2026. All 55 reference inventory IDs and the three accepted forms are reconciled below. **Adopt** adds the capability to the existing ERP; **combine** adds configuration/UI while retaining existing scope, finance, records or licensing behavior. This is implementation and test evidence, not a claim that every printer, operating system or concurrent database deployment was exercised. [Verification and limits](README.md).

| ID | Decision and resulting behavior | Implementation / evidence |
| --- | --- | --- |
| F01 | Adopt company brand catalogue and origin country. | `fleet/catalog_models.py`, `catalog_screens.py`; catalogue tests; browser created QA-BUS. |
| F02 | Adopt reusable brand-linked vehicle models and defaults. | Fleet models/forms; company-scoped choice/default tests. |
| F03 | Adopt transmission, traction, doors, horsepower, payload specifications. | Fleet model/form validation and catalogue tests. |
| F04 | Combine configurable categories with legacy vehicle kind compatibility. | Fleet additive migration/backfill, scoped editors. |
| F05 | Combine fuel catalogue with existing legacy fuel values. | Fleet catalogue migration and vehicle form tests. |
| F06 | Adopt transmission and traction catalogues. | Fleet editors/routes; browser HTTP200 for both. |
| F07 | Adopt configurable vehicle tags. | Fleet M2M field, scoped choices; tag editor HTTP200. |
| F08 | Combine configurable mandatory/expiring document types with existing departure guards. | Fleet document validation and `trips/services.py` checks; expiry tests. |
| F09 | Adopt intervention types and dated/costed intervention records; keep breakdown workflow. | Fleet catalogues and intervention editor; no unverified automatic maintenance workflow claimed. |
| F10 | Adopt company/agency parking locations and vehicle assignment. | Fleet parking/editor; company-scoped relation tests. |
| F11 | Adopt code, colour, manufacture year and registration date. | Fleet richer VehicleForm/model tests. |
| F12 | Adopt catalogue/purchase/residual values and fiscal horsepower. | Fleet model/form fields and numeric validation. |
| F13 | Combine category revenue percentages with existing partner settlement and immutable trip snapshots. | `trips/services.py`; category/zero/override/backfill tests; five late-assignment/snapshot regressions. |
| F14 | Combine configurable crew types/is_driver with historical roles. | Fleet classification/validation tests; live licence required indicator JS tests. |
| F15 | Adopt agency assignment for transport crew. | Fleet CrewMember/CrewForm and scoped branch tests. |
| T01 | Adopt named ordered time bands and schedule/trip links. | `transport/models.py`, screens/forms; rules tests; editor HTTP200. |
| T02 | Combine effective plan dates with existing weekdays and bulk trip generation. | `trips` schedule generation boundary tests. |
| T03 | Adopt configurable operational voyage types; keep ticket trip types separately. | Transport VoyageType seed/editor and trip integration. |
| T04 | Combine dated loyalty rules with existing loyalty defaults and balances. | Transport rules + `ticketing/loyalty.py`; rule selection/date tests. |
| T05 | Combine fare currency with existing conversion/collection rules. | Fare model/editor and currency tests. |
| T06 | Adopt validity dates in fare editor; retain effective fare selection. | Transport forms/screens and date-boundary regressions. |
| T07 | Adopt type weight/volume limits and enforce registration limits. | ParcelType configuration, courier registration validation/tests. |
| T08 | Adopt English parcel-type label. | Transport model/form and rules tests. |
| T09 | Combine company warning horizon with existing document alerts. | FleetSettings and warning boundary tests; editor HTTP200. |
| T10 | Adopt ticket-expiration policy within existing ticket lifecycle. | Transport settings and ticket expiry rules tests. |
| T11 | Combine configurable start/stop delays with automatic trip transitions. | Transport settings and `trips/services.py` transition tests. |
| T12 | Combine configurable shift duration/planning with existing open/count/close. | Treasury services; start/end boundary and expired-session tests. |
| T13 | Combine optional partial withdrawals with delivered-piece counters and handover history. | Courier delivery migration/services; partial COD once, rollback and legacy counter tests. |
| P01 | Adopt per-workstation helper setup/pairing and browser fallback. | Documents workstation page; twelve mappings visible; helper loopback tests. |
| P02 | Adopt per-document local printer mappings and shared routing. | `ui/printing.js`, canonical scoped document resolver; Node retry/initialization tests. |
| P03 | Combine form-based ticket design with existing advanced document templates. | Documents print settings form; browser save/reload verified. |
| P04 | Adopt slogan/watermark/colours/stub/reverse controls. | PrintSettings and ticket template; canonical appearance tests. |
| P05 | Adopt front note, reverse terms and agency contacts. | Print settings + ticket renderer; saved front note present in PDF. |
| P06 | Combine millimetre sizes and content-height rolls with scoped canonical rendering. | Numeric/string-zero tests; ticket one page203×82.55mm, baggage label one page80×115mm. |
| P07 | Adopt separate trip and courier signature lists. | Settings form and print wrapper; signature tests. |
| P08 | Adopt footer, generated timestamp and optional page-number CSS. | PrintSettings/wrapper tests; footer/time visible in PDF. Cross-browser/driver output still needs hardware check. |
| C01 | Combine planned sessions with existing financial sessions. | Treasury planning route/service; overlap, activation-window and manager/scope checks. |
| C02 | Adopt human session title alongside generated number. | Treasury model/form/planning and focused tests. |
| C03 | Combine denomination catalogue with immutable counting snapshots. | Treasury catalogue/count snapshot tests; till browser display. |
| C04 | Combine non-cash value catalogue with existing counting. | ValueType editor and immutable count tests. |
| C05 | Combine configurable payment codes with canonical accounting payment modes. | PaymentMethod editor/services and entry choice tests. |
| C06 | Adopt requires_payment policy; remove hardcoded paid GIFT bypass. | Treasury/courier/ticket services; collected GIFT and refund regression tests. |
| C07 | Combine per-category refund policies with existing cancellation and audit transactions. | Treasury policy/services; scoped unified refund rollback tests. |
| C08 | Adopt fixed or percentage penalties with bounded refund amounts. | Refund rules tests; atomic rollback when collection session missing. |
| C09 | Combine cash-register journal mapping with explicit existing accounting import-journal choice. | Treasury field/form and journal scope validation; no automatic import journal substitution. |
| C10 | Combine transport negative-balance toggle with existing balance locking; retain Business/Payroll controls. | Treasury atomic balance services and financial-integrity tests. |
| C11 | Combine one reference lookup with existing ticket/baggage/parcel refund actions. | Treasury refund view; HTTP409 for session conflicts and rollback regressions. |
| C12 | Adopt home-delivery queue using existing delivery address/fee records. | Courier queue/view and scope tests; browser HTTP200. |
| A01 | Adopt unified transport report launcher. | Stats launcher; twelve report choices visible in browser. |
| A02 | Combine printable/CSV reports with real PDF and XLSX attachments. | Stats exports and authorization tests; saved PDF/XLSX/CSV files inspected. Browser download event limitation documented. |
| A03 | Adopt production by branch ID/month; keep distinct agencies with duplicate names. | Stats report grouping regression; spreadsheet/CSV totals agree. |
| A04 | Adopt annual ticket/baggage/parcel/client charts beside existing dashboard. | Stats annual view; four browser charts and screenshot. |
| A05 | Combine atomic institution provisioning with explicit deployment-only global operator authority. | Plateforme institution services, credential-bound grants, IAM protection and sync deny-list; 78 administration/core/IAM/sync tests passed with one skip. Browser operator creation and clerk403 verified. |
| A06 | Adopt commercial prices/limits/API terms as contractual metadata; keep signed licences as enforcement authority. | Plateforme commercial package model/form; browser saved MOG-QA; new institution has ADMIN only. |
| A07 | Adopt slogan, legal form, CNPS, VAT and postal code with blank-compatible migration/versioned edits. | Core forms/model + institution editor/security tests. |
| FORM-TICKET | Combine one full-page grouped form with existing reservations, holds, customer lookup, received/change and atomic payments. | Ticket HTTP/Node regressions; browser sale/reservation and mobile390px. |
| FORM-BAGGAGE | Adopt centered single modal, visible weight, optional ticket/manual owner, payment preview; retain immutable registered financial fields. | Courier entry HTTP tests; browser ticket-owner autofill,8kg/two bags/1,000XAF and mobile fit. |
| FORM-PARCEL | Replace four-step wizard with all sections together; include optional sender ID type/number and retain nature/units/scoped pricing. | Courier migration0008 and PASSPORT/blank HTTP receipt/persistence tests; browser500XAF registration and mobile fit. |

## Reference candidates intentionally kept separate

Subscription and domain frontends were traced to fixture `assets/JSON/subscription.json`; feature flags had no runtime consumers established by inspection. Keep signed module licensing and deployment-controlled hosts. Do not present recurring billing, DNS automation or a second entitlement system as implemented. Exact inspected reference files and authority decisions are in the [administration notes](../superpowers/plans/2026-12-11-administration-adoption-notes.md).

## Existing stronger behavior retained

Seat availability/holds, atomic collection/refunds, register ownership, company/agency scopes, audit and numbering, immutable count/commission snapshots, legacy financial backfills, signed licences and explicit profile administration remain authoritative. Print failures never retry financial submission. Ordinary company superusers do not acquire global institution authority.
