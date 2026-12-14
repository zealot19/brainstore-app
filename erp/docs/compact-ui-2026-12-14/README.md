# Compact application forms — 14 December 2026

The shared screen stylesheet now uses 13 px body and entry text, 32 px desktop fields (previously 42 px), 28 px page titles (previously 48 px on the sampled laptop), smaller buttons and closer spacing. Wide record forms use three columns where space permits. Ticket journey/customer details and parcel sender/recipient groups share a row. The invoice tax/payment panel uses three columns on wide screens. Full-width notes and existing wizard steps remain available.

On phones, fields use 40 px height and 16 px entry text, with stacked groups. Long forms continue scrolling inside their dialog; the dialog's action bar remains visible. Print styles are separate: the sampled page retained 15 px body text, 42 px fields and 48 px heading under print emulation.

## Browser verification

Local Amour Mezam demonstration, Chrome, 100% scale. Tests opened new forms and existing user/contract wizard steps without saving records or performing financial transactions. Calculated transport summaries were allowed to finish before the final laptop measurements.

| Form | 1366 × 768 | 1280 × 720 |
|---|---|---|
| Ticket sale | No scrolling | No scrolling |
| User — new | No scrolling | No scrolling |
| Employment contract — new | No scrolling | No scrolling |
| Purchase invoice — initial line | No scrolling | No scrolling |
| Accounting entry — initial lines | No scrolling | No scrolling |
| Baggage registration | No scrolling | No scrolling |
| Parcel registration | No scrolling | No scrolling |

All fourteen measurements have zero page/body horizontal overflow and a visible primary action; see [raw measurements](laptop-checks.json). Every step of an existing user (Identity, Contacts, Access) and employment contract (Presentation, Classification, Remuneration, Benefits) was also opened at 1280 × 720 with no internal scrolling.

At 1024 × 768 and 390 × 844, the same seven initial forms had no page or dialog-body horizontal overflow. Longer forms required vertical scrolling at those sizes. Mobile dialog actions remained visible after opening animations finished. Tables of document/accounting lines retain their own horizontal scrolling on narrow screens. Additional line items, validation messages, large selections and expanded panels may require scrolling even on a laptop; these results apply to the sampled forms and data, not every possible state.

Keyboard verification: entering a customer name, tabbing to the phone field, entering a phone and a received amount worked; values were cleared without submitting. Dark theme was inspected for ticket and parcel forms, and light theme for the invoice.

## Checks

- `manage.py check`: no issues.
- `pytest apps/ui/tests/test_daily_ux_locale.py apps/ui/tests/test_qa_regressions.py apps/ticketing/tests/test_single_form.py -q`: 27 tests passed.
- `git diff --check`: passed.

## Screenshots

- [Ticket sale at 1280 × 720](ticket-1280x720.png)
- [Parcel registration at 1280 × 720](parcel-1280x720.png)
- [Invoice, light theme, at 1280 × 720](invoice-light-1280x720.png)
