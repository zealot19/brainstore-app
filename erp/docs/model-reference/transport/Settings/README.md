# transport.Settings

Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

[Transvia / transport policy and references](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `transport_settings`.
- Source: [Declaration](../../../../apps/transport/models.py#L17).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `OneToOneField` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [ticket_format](ticket_format.md) | `CharField` | The ticket numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering. |
| [ticket_size](ticket_size.md) | `PositiveSmallIntegerField` | The zero-padded sequence digit width used to generate ticket numbers. |
| [baggage_format](baggage_format.md) | `CharField` | The baggage registration numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering. |
| [baggage_size](baggage_size.md) | `PositiveSmallIntegerField` | The zero-padded sequence digit width used to generate baggage registration numbers. |
| [parcel_format](parcel_format.md) | `CharField` | The parcel shipment numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering. |
| [parcel_size](parcel_size.md) | `PositiveSmallIntegerField` | The zero-padded sequence digit width used to generate parcel shipment numbers. |
| [trip_format](trip_format.md) | `CharField` | The trip numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering. |
| [trip_size](trip_size.md) | `PositiveSmallIntegerField` | The zero-padded sequence digit width used to generate trip numbers. |
| [customer_format](customer_format.md) | `CharField` | The loyalty customer numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering. |
| [customer_size](customer_size.md) | `PositiveSmallIntegerField` | The zero-padded sequence digit width used to generate loyalty customer numbers. |
| [session_format](session_format.md) | `CharField` | The cash session numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering. |
| [session_size](session_size.md) | `PositiveSmallIntegerField` | The zero-padded sequence digit width used to generate cash session numbers. |
| [explanation_format](explanation_format.md) | `CharField` | The cash explanation request numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering. |
| [explanation_size](explanation_size.md) | `PositiveSmallIntegerField` | The zero-padded sequence digit width used to generate cash explanation request numbers. |
| [loyalty_enabled](loyalty_enabled.md) | `BooleanField` | Enables the transport loyalty-points workflow. |
| [points_one_way](points_one_way.md) | `PositiveSmallIntegerField` | The loyalty points awarded for an eligible one-way ticket under this rule/default. |
| [points_return](points_return.md) | `PositiveSmallIntegerField` | The loyalty points awarded for an eligible outward/return ticket under this rule/default. |
| [points_for_gift](points_for_gift.md) | `PositiveSmallIntegerField` | The point cost/threshold configured for a loyalty reward redemption. |
| [gift_label](gift_label.md) | `CharField` | The description of the loyalty reward offered when points are redeemed. |
| [archiving_enabled](archiving_enabled.md) | `BooleanField` | Enables the configured transport archiving policy; the per-record age thresholds are separate settings. |
| [archive_days_trip](archive_days_trip.md) | `PositiveSmallIntegerField` | The configured age in days after which eligible trips can be archived when archiving is enabled. |
| [archive_days_ticket](archive_days_ticket.md) | `PositiveSmallIntegerField` | The configured age in days after which eligible tickets can be archived when archiving is enabled. |
| [archive_days_baggage](archive_days_baggage.md) | `PositiveSmallIntegerField` | The configured age in days after which eligible baggage registrations can be archived when archiving is enabled. |
| [archive_days_parcel](archive_days_parcel.md) | `PositiveSmallIntegerField` | The configured age in days after which eligible parcel shipments can be archived when archiving is enabled. |
| [gl_ticket](gl_ticket.md) | `CharField` | The ledger account number/prefix proposed for ticket revenue in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key. |
| [gl_baggage](gl_baggage.md) | `CharField` | The ledger account number/prefix proposed for baggage revenue in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key. |
| [gl_parcel](gl_parcel.md) | `CharField` | The ledger account number/prefix proposed for parcel/delivery revenue in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key. |
| [gl_third_party](gl_third_party.md) | `CharField` | The ledger account number/prefix proposed for third-party balances in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key. |
| [gl_commission](gl_commission.md) | `CharField` | The ledger account number/prefix proposed for commission charges in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key. |
| [gl_retention](gl_retention.md) | `CharField` | The ledger account number/prefix proposed for retained revenue in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key. |
| [gl_surplus](gl_surplus.md) | `CharField` | The ledger account number/prefix proposed for cash surpluses in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key. |
| [gl_shortage](gl_shortage.md) | `CharField` | The ledger account number/prefix proposed for cash shortages in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key. |
| [label_session_open](label_session_open.md) | `CharField` | The wording used to describe/open cash sessions in the configured transport workflow. |
| [label_session_close](label_session_close.md) | `CharField` | The wording used to describe/close cash sessions in the configured transport workflow. |
| [surplus_tolerance](surplus_tolerance.md) | `PositiveIntegerField` | The allowed positive cash discrepancy before the configured explanation/control policy is triggered. |
| [shortage_tolerance](shortage_tolerance.md) | `PositiveIntegerField` | The allowed cash shortage before the configured explanation/control policy is triggered. |
| [explanation_due_hours](explanation_due_hours.md) | `PositiveSmallIntegerField` | The default response deadline in hours for generated cash-explanation requests. |
| [max_pending_explanations](max_pending_explanations.md) | `PositiveSmallIntegerField` | The maximum unresolved cash-explanation requests tolerated by configured cashier controls. |
| [subject_surplus](subject_surplus.md) | `CharField` | The subject proposed for an explanation request about a cash surplus. |
| [subject_shortage](subject_shortage.md) | `CharField` | The subject proposed for an explanation request about a cash shortage. |
| [auto_print_ticket](auto_print_ticket.md) | `BooleanField` | The transport policy requesting automatic ticket printing after a successful sale. |
| [auto_sms](auto_sms.md) | `BooleanField` | Enables relevant automatic transport SMS generation; delivery still depends on gateway configuration, credit and dispatch results. |
| [ticket_expiry_days](ticket_expiry_days.md) | `PositiveSmallIntegerField` | The default ticket-validity duration in days used to compute its expiration. |
| [departure_delay_hours](departure_delay_hours.md) | `DecimalField` | The configured delay in hours used by automatic departure-state handling. |
| [arrival_delay_hours](arrival_delay_hours.md) | `DecimalField` | The configured delay in hours used by automatic arrival-state handling. |
| [late_tolerance_minutes](late_tolerance_minutes.md) | `PositiveSmallIntegerField` | The tolerated lateness in minutes used by relevant trip/passenger timing controls. |
| [release_unpaid_minutes](release_unpaid_minutes.md) | `PositiveSmallIntegerField` | The unpaid-reservation release delay in minutes. Blank/null can fall back to the configured tolerated-lateness rule where implemented. |
| [unpaid_reservations_per_trip](unpaid_reservations_per_trip.md) | `PositiveSmallIntegerField` | The company default ceiling for unpaid reservations on a trip. |
| [default_transit_fee](default_transit_fee.md) | `PositiveIntegerField` | The default extra transit amount proposed in ticket pricing when the fare does not override it. |
| [free_baggage_kg](free_baggage_kg.md) | `PositiveSmallIntegerField` | The baggage-weight allowance covered before configured extra-weight/piece pricing applies. |
| [predeparture_check_required](predeparture_check_required.md) | `BooleanField` | Requires the departure-compliance check before the trip can start, subject to the authorized override workflow. |
| [driver_required](driver_required.md) | `BooleanField` | Requires an eligible driver in the trip crew for the relevant departure checks. |
| [courier_vat_rate](courier_vat_rate.md) | `DecimalField` | The VAT percentage configured for parcel/baggage accounting calculations. |
| [penalty_over_24h](penalty_over_24h.md) | `DecimalField` | The configured ticket-cancellation deduction percentage for the more-than-24-hours timing band. |
| [penalty_under_24h](penalty_under_24h.md) | `DecimalField` | The configured ticket-cancellation deduction percentage for the less-than-24-hours timing band. |
| [penalty_after_departure](penalty_after_departure.md) | `DecimalField` | The configured ticket-cancellation deduction percentage for the after-departure timing band where cancellation is allowed. |
| [parcel_price_per_kg](parcel_price_per_kg.md) | `PositiveIntegerField` | The base per-kilogram rate used by configured parcel pricing. |
| [parcel_value_rate](parcel_value_rate.md) | `DecimalField` | The declared-value percentage/component used in configured parcel pricing. |
| [parcel_long_distance_km](parcel_long_distance_km.md) | `PositiveIntegerField` | The route-distance threshold in kilometres used for the long-distance parcel pricing adjustment. |
| [parcel_long_distance_factor](parcel_long_distance_factor.md) | `DecimalField` | The multiplier applied when a parcel route meets the configured long-distance condition. |
| [baggage_extra_piece_price](baggage_extra_piece_price.md) | `PositiveIntegerField` | The configured extra-piece charge used by baggage pricing. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [version](version.md) | `PositiveIntegerField` | The transport-settings revision counter stored by its configuration workflow; this model does not inherit BaseModel’s automatic save-version increment. |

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
