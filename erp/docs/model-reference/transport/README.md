# Transvia / transport policy and references

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [transport.DatedRule](DatedRule/README.md) | 11 | Abstract validity-date fields reused by dated transport rules. |
| [transport.Fare](Fare/README.md) | 21 | A dated, currency-specific price for a route/station pair, fare class and one-way/return journey. |
| [transport.FareClass](FareClass/README.md) | 12 | A transport fare/service category used to match schedules, trips and fares. |
| [transport.LoyaltyRule](LoyaltyRule/README.md) | 18 | A dated points-earning/redemption rule selected by priority and effective date. |
| [transport.OperationType](OperationType/README.md) | 18 | A classified treasury expense/receipt type with default amount and ledger-account mapping. |
| [transport.ParcelNature](ParcelNature/README.md) | 12 | A content/nature classification for freight. |
| [transport.ParcelType](ParcelType/README.md) | 21 | A parcel/baggage category with size limits, price bounds and usage restrictions. |
| [transport.Route](Route/README.md) | 15 | An origin/destination route with distance and an ordered intermediate-stop list. |
| [transport.RouteStop](RouteStop/README.md) | 5 | One station’s position in a route’s intermediate-stop sequence. |
| [transport.SeatMap](SeatMap/README.md) | 14 | A reusable physical seating-grid definition with a computed usable-seat count. |
| [transport.Settings](Settings/README.md) | 65 | Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules. |
| [transport.Station](Station/README.md) | 16 | A departure/arrival/intermediate station, optionally associated with a company branch. |
| [transport.TimeBand](TimeBand/README.md) | 15 | A named departure-time interval used to classify planning slots and trips. |
| [transport.VoyageType](VoyageType/README.md) | 13 | A named trip/service type and its default-selection flag. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
