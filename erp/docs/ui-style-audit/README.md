# UI styling audit and fixes

Completed against the current implementation on `codex/reference-adoption-20261211`. The browser used the isolated MOGHAMO QA database; screenshots contain synthetic data.

## Pages identified and corrected

| Page | Observed issue | Result |
| --- | --- | --- |
| Session planning — `/transport/tresorerie/planification/` | Interactive form used the white print-paper container. In dark mode, inputs had `#111` text on `#1d1d1f`. Fields and session list lacked normal spacing. | Themed cards, grouped fields, explicit labels, consistent header/actions and styled session table/empty state. |
| Refunds — `/transport/tresorerie/remboursements/` | Bare search toolbar and print-styled result area. | Search card, distinct result cards/statuses, spaced reason/action fields and useful empty states. |
| Home delivery — `/transport/colisage/domicile/` | Print styling around operational forms, ungrouped fields and unstyled handover history. | Themed scheduling/delivery cards, status navigation, mobile field groups, formatted history table. Empty and populated states checked. |
| Report launcher — `/transport/statistique/` | Print-paper form with vertically stacked controls and inconsistent heading. | Standard heading, grouped report/date/format controls and aligned primary action. |
| Annual activity — `/transport/statistique/annuel/` | Reused asymmetric 2:1 grid, so chart sizes differed; plain monthly table and inconsistent filter. | Equal chart cards, responsive single-column charts, themed monthly table/filter; white/black print rendering retained. |
| Workstation printers — `/configuration/imprimantes/` | Plain mapping table compressed selects on mobile; setup and mappings ran together. | Separate connection/mapping cards; mappings stack vertically on narrow screens. |
| Document configuration — `/configuration/impression/` | One long mixed field list, detached checkboxes, cards without section spacing, plain paper-size table. | Seven sections, labeled switches, consistent file/text controls and mobile paper-size columns. |
| Commercial offer editor — `/plateforme/offres/nouvelle/` and edit route | Raw default inputs were 28px high; checkbox widgets were unstyled, with a long single-column form. | Standard 42px inputs, switches, grouped identity/pricing/contract sections and aligned actions. |
| Institution editor — `/plateforme/institutions/nouvelle/` and edit route | Flat single-column field list and inconsistent checkbox treatment. | Identity/legal/contact/contract/initial-admin sections and shared responsive field rendering. |
| Aged balances — `/commerce/balance-agee/` | Filter inputs stacked without field spacing or grouped actions; inconsistent heading. | Standard filter card, responsive fields, right-aligned amounts and results table. |
| Bank reconciliation — `/commerce/rapprochement/` | Import/filter controls had no field grouping; file input and matching actions were cramped. | Grouped import/filter cards, styled file control, preview/statement sections and aligned matching controls. |
| Cashier opening — `/transport/tresorerie/ma-caisse/` | Session-title input was outside the padded form body. Expiry message used print-paper styling. | Title placed with the other labeled fields; expiry uses the normal status banner. |

The shared mobile header also allowed breadcrumb text to paint over the search/session/language controls. Narrow headers now reserve space for the controls and omit the redundant breadcrumb; the page title remains visible below. Desktop breadcrumbs truncate within their available width. No header overlap or horizontal page overflow at 320, 390, 768 or 1440px.

## Evidence

Before: [planning](stable-before-0.png), [annual charts](stable-before-1.png), [commercial editor](stable-before-2.png). These captures disable entry animations so opacity does not distort the comparison.

After:

- Planning: [desktop](operational-0-desktop.png), [mobile](operational-0-mobile.png), [light theme](planning-light-desktop.png).
- Annual charts: [desktop](operational-4-desktop.png), [mobile](operational-4-mobile.png).
- Business reconciliation: [desktop](operational-6-desktop.png), [mobile](operational-6-mobile.png).
- Printers: [desktop](settings-0-desktop.png), [mobile](settings-0-mobile.png).
- Document settings: [desktop](settings-1-desktop.png), [mobile](settings-1-mobile.png).
- Commercial editor: [desktop](settings-2-desktop.png), [mobile](settings-2-mobile.png).
- Institution editor: [desktop](settings-3-desktop.png), [mobile](settings-3-mobile.png).
- Populated delivery queue: [desktop](home-delivery-populated-desktop.png), [mobile](home-delivery-populated-mobile.png).
- Cashier opening: [desktop](till-closed-desktop.png), [mobile](till-closed-mobile.png).

[Original measurements](before.json), [confirmed contrast reproduction](reproduction.json), [final route/mobile checks](after.json), [print and cashier checks](print-and-till.json).

All eleven redesigned routes returned HTTP200. Their final mobile document width equals the 390px viewport; all interactive tables use the shared table styling and no operational form uses `.paper`. The twelfth route's closed state was checked separately. Printer/document controls stayed inside the viewport. The annual report's five cards retained white backgrounds and `#111` text under print media.

## Verification

- **39 passed**: treasury reference adoption, Business visibility and visibility-hardening tests.
- **20 passed**: document printing and institution-console tests.
- **16 passed**: courier entry forms and transport page/form/trip-sheet rendering smoke tests.
- **27 passed**: browser JavaScript tests.
- Django system check: no issues. Git whitespace check: clean.

Browser interactions also verified an existing ticket refund lookup, a synthetic commercial offer save, document-settings save/reload with all 24 paper fields/QR state preserved, opening the selected production report through the report launcher, and pressing Enter in the aged-balance date field to generate the report without starting a CSV export. See [keyboard evidence](keyboard.json). The grouped settings expose every existing field once; only agencies and paper sizes use their separate editors.

No financial service, licence rule, production data or printer hardware was changed. UI-only fixtures and one test offer were created in the isolated QA database. The full 473-test suite from the previous implementation checkpoint was not repeated for these styling changes; the relevant 75 Python tests and 27 JavaScript tests above were run fresh.

## Checkpoints

- `4689553`: operational/reporting/Business pages and shared responsive workspace styling; committed and pushed.
- `36a0831`: document/administration form sections, shared field controls, responsive printer/paper tables and mobile header; committed and pushed.
