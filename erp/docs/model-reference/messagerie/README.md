# Pilotis / mail and internal messages

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [messagerie.InternalMessage](InternalMessage/README.md) | 9 | A message/draft inside the application, distinct from SMTP/IMAP mail. |
| [messagerie.InternalMessage_attachments](InternalMessage_attachments/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by messagerie.InternalMessage. Each row represents one association, not a separate business transaction. |
| [messagerie.InternalRecipient](InternalRecipient/README.md) | 7 | One internal-message recipient’s delivery kind, read state and local deletion state. |
| [messagerie.MailAccount](MailAccount/README.md) | 20 | A user/system mailbox connection, with encrypted credentials and synchronization/test state. |
| [messagerie.MailAttachment](MailAttachment/README.md) | 6 | A file belonging to a cached external email message. |
| [messagerie.MailMessage](MailMessage/README.md) | 15 | A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents. |
| [messagerie.MailServer](MailServer/README.md) | 21 | Incoming and outgoing mail server settings shared by company mail accounts. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
