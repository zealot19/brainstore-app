# Shared instance synchronization

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [sync.AgencyPresence](AgencyPresence/README.md) | 3 | The master’s last heartbeat from an agency node. |
| [sync.ChangeLog](ChangeLog/README.md) | 9 | The local append-only change outbox used to replicate registered model row changes between instances. |
| [sync.OnlineBookingJob](OnlineBookingJob/README.md) | 13 | A master-to-agency job relaying an online booking request; its result is separate from ordinary model replication. |
| [sync.Site](Site/README.md) | 11 | A configured central or agency replication endpoint and its observed health. |
| [sync.SyncBatch](SyncBatch/README.md) | 10 | A summary of one push/pull synchronization run and its operation/error counts. |
| [sync.SyncConflict](SyncConflict/README.md) | 9 | A recorded disagreement between local/remote row versions and the resolution taken. |
| [sync.SyncCursor](SyncCursor/README.md) | 3 | An agency node’s watermark for the last master change-log item pulled. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)
