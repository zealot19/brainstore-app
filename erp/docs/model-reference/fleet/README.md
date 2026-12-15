# Transvia / fleet

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [fleet.Breakdown](Breakdown/README.md) | 14 | A vehicle breakdown diagnosis and repair/availability status. |
| [fleet.Catalog](Catalog/README.md) | 12 | Abstract company fleet catalogue with a code, display label and active flag. |
| [fleet.CrewMember](CrewMember/README.md) | 19 | An operational crew member assigned to planned/actual trips; it is not the HR employee/contract record. |
| [fleet.CrewType](CrewType/README.md) | 13 | A crew category whose driver flag controls driving-licence requirements and legacy role alignment. |
| [fleet.DocumentType](DocumentType/README.md) | 14 | A vehicle document category and its predeparture/expiry requirements. |
| [fleet.FleetSettings](FleetSettings/README.md) | 10 | Company-wide vehicle-document expiry warning lead time. |
| [fleet.FuelType](FuelType/README.md) | 12 | A selectable vehicle fuel category. |
| [fleet.Intervention](Intervention/README.md) | 16 | A dated vehicle service/contract intervention, its mileage and cost. |
| [fleet.InterventionType](InterventionType/README.md) | 15 | An intervention category with optional distance/time service intervals. |
| [fleet.ParkingLocation](ParkingLocation/README.md) | 15 | A parking/storage location, optionally attached to a branch. |
| [fleet.Partner](Partner/README.md) | 22 | A vehicle owner/operator partner, including the company’s own fleet and revenue-retention settings. |
| [fleet.ScopedFleetModel](ScopedFleetModel/README.md) | 9 | Shared fleet model validation rejecting related records from a different company or logically deleted records. |
| [fleet.TractionType](TractionType/README.md) | 12 | A selectable traction/drivetrain category. |
| [fleet.TransmissionType](TransmissionType/README.md) | 12 | A selectable gearbox/transmission category. |
| [fleet.Vehicle](Vehicle/README.md) | 44 | A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates. |
| [fleet.VehicleBrand](VehicleBrand/README.md) | 13 | A selectable vehicle manufacturer/brand. |
| [fleet.VehicleCategory](VehicleCategory/README.md) | 12 | A selectable business category for classifying vehicles. |
| [fleet.VehicleDocument](VehicleDocument/README.md) | 15 | A vehicle’s numbered/dated document, used for expiry alerts and departure readiness. |
| [fleet.VehicleModel](VehicleModel/README.md) | 20 | A manufacturer’s model and its default technical characteristics. |
| [fleet.VehicleTag](VehicleTag/README.md) | 13 | A colored label used to group/filter vehicles. |
| [fleet.Vehicle_tags](Vehicle_tags/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by fleet.Vehicle. Each row represents one association, not a separate business transaction. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
