# Transvia / journeys

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [trips.CommissionRule](CommissionRule/README.md) | 19 | A percentage commission rule selected for a matching trip/route/vehicle context. |
| [trips.PredepartureCheck](PredepartureCheck/README.md) | 10 | The recorded departure checklist, blocking/warning results and any authorized override. |
| [trips.RoadFeeRule](RoadFeeRule/README.md) | 20 | A road-fee rule for a matching trip, with its operation type and amount. |
| [trips.RuleCriteria](RuleCriteria/README.md) | 18 | Abstract optional match criteria shared by commission and road-fee rules; blank criteria mean unrestricted matching. |
| [trips.ScheduleSlot](ScheduleSlot/README.md) | 22 | A recurring, dated weekday/time plan from which individual trips can be generated. |
| [trips.ScheduleSlot_crew](ScheduleSlot_crew/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by trips.ScheduleSlot. Each row represents one association, not a separate business transaction. |
| [trips.Trip](Trip/README.md) | 41 | An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps. |
| [trips.TripEvent](TripEvent/README.md) | 8 | A chronological operational event for a trip, with actor and optional structured details. |
| [trips.Trip_crew](Trip_crew/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by trips.Trip. Each row represents one association, not a separate business transaction. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
