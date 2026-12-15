# Pilotis / modules and platform

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [plateforme.BackgroundJob](BackgroundJob/README.md) | 19 | A durable at-least-once work item with deduplication, retries and a worker lease. |
| [plateforme.Backup](Backup/README.md) | 21 | An instance-local module backup/archive with integrity, encryption and restoration metadata. |
| [plateforme.CommercialPackage](CommercialPackage/README.md) | 11 | Commercial offer metadata and limits; it is not the signed licence that authorizes module access. |
| [plateforme.InstalledModule](InstalledModule/README.md) | 26 | The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration. |
| [plateforme.InstitutionCommercialProfile](InstitutionCommercialProfile/README.md) | 3 | The commercial offer assigned to a tenant company. |
| [plateforme.MaintenanceRun](MaintenanceRun/README.md) | 7 | A record of a maintenance operation and the space/items it freed. |
| [plateforme.ModuleUpdateJob](ModuleUpdateJob/README.md) | 15 | Progress, pre-update backup and outcome of a module package installation/update job. |
| [plateforme.PlatformOperatorGrant](PlatformOperatorGrant/README.md) | 3 | An explicit, instance-local grant of platform-level authority, separate from company profiles. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
