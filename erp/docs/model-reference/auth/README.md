# Django framework / permissions

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [auth.Group](Group/README.md) | 3 | Django’s framework permission group; application company profiles are separate iam.Profile records. |
| [auth.Group_permissions](Group_permissions/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by auth.Group. Each row represents one association, not a separate business transaction. |
| [auth.Permission](Permission/README.md) | 4 | Django’s framework model permission identified by content type and codename. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
