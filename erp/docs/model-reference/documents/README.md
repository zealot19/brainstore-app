# Shared document rendering

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [documents.DocumentTemplate](DocumentTemplate/README.md) | 23 | A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users. |
| [documents.DocumentTemplateVersion](DocumentTemplateVersion/README.md) | 8 | An immutable-style historical copy of one template revision’s source and parameters. |
| [documents.DocumentTemplate_users](DocumentTemplate_users/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by documents.DocumentTemplate. Each row represents one association, not a separate business transaction. |
| [documents.PrintSettings](PrintSettings/README.md) | 32 | Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
