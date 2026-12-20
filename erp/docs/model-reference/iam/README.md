# Pilotis / identity and access

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [iam.FunctionCatalog](FunctionCatalog/README.md) | 9 | A function within a module, used to group screens/actions in permission assignment. |
| [iam.LoginAttempt](LoginAttempt/README.md) | 6 | An authentication attempt and outcome, used for security tracing. |
| [iam.MfaDevice](MfaDevice/README.md) | 7 | Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential. |
| [iam.ModuleCatalog](ModuleCatalog/README.md) | 6 | Catalogue of the module codes understood by the application’s access-control system. |
| [iam.PasswordHistory](PasswordHistory/README.md) | 5 | A historical password hash used to prevent reuse; it is not a recoverable password. |
| [iam.PasswordResetToken](PasswordResetToken/README.md) | 7 | A hashed, expiring, single-use token record for account activation or password reset. |
| [iam.PrivilegeCatalog](PrivilegeCatalog/README.md) | 9 | One action permission belonging to a function, such as read, create or validate. |
| [iam.Profile](Profile/README.md) | 12 | A company role/profile whose module, function and privilege grants are stored in separate membership records. |
| [iam.ProfileFunction](ProfileFunction/README.md) | 5 | A profile’s enabled function membership within the module catalogue. |
| [iam.ProfileModule](ProfileModule/README.md) | 5 | A profile’s enabled module membership; enabling a module alone does not grant every action. |
| [iam.ProfilePrivilege](ProfilePrivilege/README.md) | 5 | A profile’s explicit grant of an action permission. |
| [iam.SyncStamped](SyncStamped/README.md) | 3 | Shared UUID and timestamps for synchronized permission/catalogue rows without their own company field. |
| [iam.User](User/README.md) | 40 | An individual application account, with identity, authentication state, branch access and assigned profiles. |
| [iam.UserSession](UserSession/README.md) | 13 | An instance-local application session used for inactivity locking, session limits and remote closure. |
| [iam.User_branches](User_branches/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by iam.User. Each row represents one association, not a separate business transaction. |
| [iam.User_profiles](User_profiles/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by iam.User. Each row represents one association, not a separate business transaction. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
