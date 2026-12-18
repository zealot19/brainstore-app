# Authenticator protection for privileged access

Administrators, platform operators, accounting users, payroll processors and holders of sensitive approval/refund/closing privileges must complete two-step verification. A user who voluntarily enrolls is also protected. Enforcement is enabled in normal application settings and checks existing sessions after deployment or privilege changes.

## Enroll

1. Sign in using your own username and password.
2. On **Vérification en deux étapes**, scan the QR code with a TOTP-compatible authenticator. You may enter **Clé de configuration manuelle** instead. QR generation is local; the secret is not sent to an external QR service.
3. Enter the six-digit **Code de vérification**, then click **Vérifier**.
4. Store the ten recovery codes somewhere protected and separate from the branch device. Each works once. The application shows them only on successful enrollment, once.
5. Click **Continuer**.

The authenticator works without internet. Its device clock and the application server clock must be accurate. An accepted authenticator code cannot be reused; after an immediate new login, wait for the next thirty-second code or use a recovery code.

The server encrypts the authenticator secret and pending enrollment secret, stores only recovery-code digests, masks verification codes in the audit, and binds session assurance to the local authenticator generation. Repeating the password step does not reset the OTP failure budget. Password-reset email links cannot remove MFA. Changing a user's role forces an unverified existing session through enrollment/verification.

## Lost authenticator

Use one saved recovery code to sign in. For replacement or when all recovery codes are lost, contact the responsible administrator. There is no password/email-only self-service bypass.

After independently verifying the person's identity, a server operator can run:

```sh
python manage.py mfa_reset --username USERNAME --actor ADMINISTRATOR --reason "Identity verified in person; lost device"
```

This command requires local server access and an active super-administrator identity. It enforces company boundaries and existing platform-operator protections, closes all sessions, removes the local authenticator and records the reason/operator in audit. A failed audit rolls the reset back. Supervise the next password login and enrollment; do not distribute somebody else's QR key or recovery codes.

## Deployment

Apply migrations before starting the upgraded web/worker processes. Arrange supervised first enrollment of existing privileged accounts: possession protection begins when the correct person enrolls the factor. Existing sessions cannot keep using privileged pages without it.

MFA factors are local to an instance and excluded from business replication. Each branch/server deployment needs enrollment and a controlled recovery procedure. Protect server encryption keys separately and document their backup/rotation. Secret-field encryption does not encrypt the whole host disk.

The legacy functional test settings disable mandatory enrollment for fixtures that do not perform interactive login. The MFA-specific security tests explicitly enable enforcement and exercise the real middleware/views/services; this fixture setting is not used by normal deployments.
