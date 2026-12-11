# HTML document layouts

User instruction: decide which properties appear on each document and decide layout through HTML, as in the existing editor. The prior restriction to branding/plain text does not meet this request.

Chosen approach: extend the existing DocumentTemplate/Jinja HTML editor, resolution and version history. No drag/drop designer or rich-text replacement. Document-specific properties are read-only dictionaries of allowlisted values and collections, never ORM objects. Existing authorization/scoped queries remain the only record source. An active HTML layout controls the entire printable content and CSS; global branding must not be forcibly added to it. Without an active layout, retain the current output.

Provide a discoverable HTML-layout catalogue for installed modules, distinct types for each actual output, starter HTML containing editable property expressions, grouped variable references, isolated live preview with sample values and save/restore history. Support text styles, tables, columns, conditional Jinja expressions/loops, logo/QR, headers/footers and page dimensions. Layout selection remains company/branch/user scoped. Unknown fields are marked in preview. Restrict scripts/resources in preview and output; preserve safe inline CSS and SVG QR.

Integrate transport tickets/baggage/parcels/manifests/ledgers/cash vouchers, reports/annual summaries, Business documents/tickets/reports, accounting entries/reports, HR mission/certificate/settlement and payroll slips/payment vouchers/reports. Existing legacy template codes remain available; new HTML codes have an explicit registry. Previews and actual print routing must use the same layout. Existing settings/printer mappings remain valid for fallback documents. No payments, user-role changes, external notices or real printer jobs are required.

Implementation decisions delegated by existing user authorization: extend current Django/Jinja stack in place, native execution, one fresh final review. Commit/push each considerable checkpoint on the existing branch. Preserve unrelated MOGHAMO files.
