# documents.PrintSettings

Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

[Shared document rendering](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `documents_printsettings`.
- Source: [Declaration](../../../../apps/documents/models.py#L66).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `OneToOneField` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [display_name](display_name.md) | `CharField` | The display identity used where a full personal dossier is not required. |
| [slogan](slogan.md) | `CharField` | Company wording shown with the identity on supported document layouts. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [address](address.md) | `TextField` | The recorded postal/street address used for contact, documents or operational location. |
| [niu](niu.md) | `CharField` | The taxpayer identifier included in the organization’s tax/contact/document details; model validation and administrative verification are separate. |
| [rccm](rccm.md) | `CharField` | The commercial-register identifier recorded for company/partner documents. |
| [logo](logo.md) | `ImageField` | The stored image used for company/user-facing document identity; the file contents live in storage rather than in this database column. |
| [watermark](watermark.md) | `ImageField` | The stored image used as a watermark by supported printed layouts. |
| [ink_color](ink_color.md) | `CharField` | The hexadecimal text/ink color used by supported printed layouts. |
| [accent_color](accent_color.md) | `CharField` | The hexadecimal accent color used by supported printed layouts. |
| [band_color](band_color.md) | `CharField` | The hexadecimal heading/band color used by supported printed layouts. |
| [ticket_width_mm](ticket_width_mm.md) | `DecimalField` | The configured ticket paper width in millimetres, distinct from legacy template pixel dimensions. |
| [ticket_height_mm](ticket_height_mm.md) | `DecimalField` | The configured ticket paper height in millimetres. |
| [ticket_reverse](ticket_reverse.md) | `BooleanField` | Whether supported ticket printing includes a reverse side. |
| [detachable_stub](detachable_stub.md) | `BooleanField` | Whether supported ticket layouts include a detachable stub. |
| [show_watermark](show_watermark.md) | `BooleanField` | Whether supported documents show the configured watermark image. |
| [show_qr](show_qr.md) | `BooleanField` | Whether supported ticket/receipt layouts show a QR code. |
| [front_note](front_note.md) | `TextField` | The configurable note printed on the front of a passenger ticket. |
| [terms](terms.md) | `TextField` | The configurable terms printed on a ticket’s reverse side. |
| [agencies](agencies.md) | `JSONField` | The printed branch/address list, stored as a list of name/address/phone objects for supported ticket reverse layouts; it is not a set of core.Branch foreign keys. |
| [trip_signatures](trip_signatures.md) | `JSONField` | The configurable signature-label entries used on supported trip documents. |
| [courier_signatures](courier_signatures.md) | `JSONField` | The configurable signature-label entries used on supported parcel/baggage documents. |
| [footer_text](footer_text.md) | `TextField` | Company wording inserted into supported document footers. |
| [show_generated_at](show_generated_at.md) | `BooleanField` | Whether supported printed documents include their generation timestamp. |
| [show_page_numbers](show_page_numbers.md) | `BooleanField` | Whether supported paged documents include page numbering. |
| [parcel_terms](parcel_terms.md) | `TextField` | The configurable conditions printed on parcel receipts. |
| [baggage_note](baggage_note.md) | `TextField` | The configurable note printed on baggage tickets/labels. |
| [paper_sizes](paper_sizes.md) | `JSONField` | A mapping from document type code to width/height in millimetres. A zero height represents a thermal roll where the print service supports it. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
