# Single-form transport entry

Status: proposed for approval.

## Intent

Use the three entry forms inspected at localhost:4200 as the layout reference for ticket sales, luggage registration, and parcel registration in the Django ERP. Each transaction uses one complete form, with related fields grouped together and one primary submission action.

## Approach

Follow the reference: a full page for ticket sales, and wide centered modals for luggage and parcels. This is the selected implementation proposal because the user explicitly requested these reference forms. Retaining the parcel wizard or the three-column ticket workspace would not deliver the requested interaction. Use the existing Django templates, form validation, and transaction services.

## Ticket sale

One vertically arranged form:

- Voyage: ticket type, route, destination, fare class; date, departure/trip, vehicle/code, and seat selector.
- Client: name, telephone, identification type and number.
- Payment: payment mode, applicable transaction reference, cash register, total, amount received/change when relevant, and print option.
- Primary action: Encaisser. Keep the existing authorized reservation action available in the same form.

Replace the present three-column trip/seat-map/customer workspace with compact form rows. Offer available seats through a selector. Selection changes refresh dependent options and pricing without clearing entered customer information. Keep existing seat holds and final server-side availability checks.

## Luggage registration

One wide modal:

- Trip and optional passenger/ticket.
- Luggage type, weight in kg, quantity, and declared value.
- Description.
- Payment mode, price, and cash register.
- Cancel and Enregistrer & encaisser actions.

Retain owner name and telephone for luggage without a linked passenger, using automatic population when a ticket is selected. Expose the existing baggage weight field in the form.

## Parcel registration

Replace the four-step wizard with one wide modal:

- Route/departure and destination.
- Sender name, telephone, and identification.
- Recipient name, telephone, and identification.
- Parcel type, optional nature, weight/unit, quantity, and declared value.
- Description and contents alongside one another.
- Payment mode, amount, and cash register.
- Cancel and Enregistrer & encaisser actions.

## Shared behavior and constraints

- Use compact rows and consistent labels, required markers, field-level errors, and a visible payment summary.
- Stack fields on narrow screens; permit vertical scrolling and keep submission controls accessible.
- Default to the operator's eligible open cash register where possible; enforce existing authorization and session rules.
- Preserve fare calculations, refunds, loyalty, receipt/label printing, numbering, audit records, and transaction boundaries.
- Keep the existing edit restrictions for registered financial records.
- No unrelated configuration or catalogue expansion is part of this change.

## Verification

Verify the three forms at desktop and mobile widths. Exercise dependent trip/seat and passenger selection, validation errors, cash-session prerequisites, ticket sale/reservation, baggage registration, and parcel registration using an isolated test dataset. Check that each transaction is recorded once and existing service rules still apply.
