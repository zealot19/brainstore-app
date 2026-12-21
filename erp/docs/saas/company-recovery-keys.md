# Preserve company recovery material

Version: 21 December 2026. SaaS feature branch; complete native export is under
implementation. Do not apply these procedures to a production database until
its deployment and recovery procedure has been verified.

## Keep recovery possible without sharing platform secrets

Goal: recover one company's encrypted configuration on another authorized server.

Before you start: use the private service-account environment. A company keyring
contains confidential material for that company. Keep it separately from backup
archives, restrict access, and use an approved password manager or offline vault.
It does not contain the platform session/signing secret or database passwords.

1. Obtain the company's recovery file through the authorized export procedure.
2. Store that file separately from the exported database and uploaded documents.
3. Record the company identifier, export identifier and software version.
4. Verify recovery into a new isolated destination using both files.
5. Retain older key versions while any backup or field still depends on them.

Result: an authorized recovery process can read that company's encrypted fields
and new archives without the platform-wide secret. Another company's keyring
cannot open them. Losing both the original keyring and its legitimate recovery
copy prevents recovery of the corresponding encrypted configuration.

## Adopt existing encrypted configuration

Existing configuration remains readable using its legitimately configured legacy
key. Before a complete export, the exporter converts stored encrypted columns
inside one database transaction to that company's keyring. It checks every
nonempty field first as it processes the transaction; an unreadable field aborts
and rolls back the conversion. It never substitutes an empty password for an
unreadable secret. This conversion does not change business record identifiers.

Old module archives still require their original configured backup key. They are
not silently converted by changing field encryption. Keep that authorized legacy
material privately until those historical packages have been replaced or retired.

## Restore operational data without restoring old account authority

Administration module recovery requires the current designated Company
Administrator in SaaS mode. Module backups exclude ownership, activation,
support, MFA, reset, login and platform-operator authority records. Recovery
also filters those records from older archives.

Existing users retain their current password, privilege flag, profiles and
account state. Missing historical users are recovered inactive, without a usable
password or administrator flag. The Company Administrator must review and
reactivate them through the ordinary account procedures. Use the explicit
administrator transfer procedure to change company ownership.
