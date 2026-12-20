# Export evidence and inspect an exit bundle

Version 1 · 20 December 2026

Goal: move a documented copy of business evidence out of the ERP and verify its contents without reposting sales, receipts or journal entries.

Before you start: sign in as a company administrator with **ADMIN.routines.export_data**, **ADMIN.routines.import** and **ADMIN.historique.export**. Complete MFA. Protect downloaded ZIPs: they contain personal and financial information in plaintext. Use an encrypted disk and an approved transfer channel.

1. Open **Administration → Portabilité**.
2. Choose one or more modules and, if needed, a single branch. Leave branch empty only for an authorized company-wide export.
3. Choose the page size, then click **Exporter une page**. Save the ZIP.
4. Read `manifest.json`. If `next_cursor` is present, paste it into **Curseur de continuation** with the same modules and branch, and export again. Repeat until it is empty. Pause business writes throughout the export for a consistent dataset.
5. For verification, select a ZIP under **Inspection** and click **Importer pour contrôle**. The source company UUID must match this installation's company.
6. Verify record, audit and file counts in the saved inspection receipt. Download the retained copy to compare the original SHA-256 checksum.

Result: the inspection copy retains original IDs, amounts, attachments and audit references. Uploading the identical ZIP again returns the same receipt. It creates no operational records or money movements. Stored inspection files use the existing encrypted archive format under the private backup directory. Back up the encryption keys separately.

## Format

Each ZIP contains `manifest.json`, `records.ndjson`, `audit.ndjson`, `identities.json`, `README.txt`, and exact file bytes under `files/`. UTF-8 records use `{model, pk, fields}`. Decimal values are strings; integer XAF amounts remain integers. File links identify the original model, UUID, field and path. Checksums detect corruption; they do not authenticate the author. Audit integer IDs must be interpreted together with `source_node`. Actor identities include no password, roles or MFA material.

Pages can reference records on other pages. Company-wide audit evidence can repeat across pages; deduplicate audit by source node and ID. Models containing credential or binary secret fields are omitted and listed in `omitted_models`; login credentials, merchant configuration, SMTP keys and operational leases are not portable business data. Branch exports include shared reference records but omit transactions whose branch ownership cannot be established. They do not replace a whole-instance backup.

Limits: 10,000 main records per page, 64 MiB compressed or expanded ZIP, 2,000 members, 100,000 records/audit events. Lower page size if necessary. A company whose audit alone exceeds a page limit needs an operator-managed, scoped migration export; do not silently omit its evidence.

## If something goes wrong

- Invalid checksum, missing attachment link, malformed record or wrong company: the upload is rejected without creating an inspection receipt. Obtain a fresh export.
- Missing media: restore the original attachment before exporting; the exporter refuses to pretend an absent file was preserved.
- Storage quota: free approved backup space or increase the company quota.
- Changed module/branch selection with a continuation cursor: restart the export with a matching selection.

## Moving into another operational system

This screen is an inspection workspace, not a live database restore. A destination adapter must map the documented records, combine every page, resolve external references, preserve IDs and audit evidence, and prove trial balances, stock, open balances and file checksums before activation. Test it in an isolated destination and obtain business approval. Repeating imports must not replay payments. Use the recovery procedure for disaster recovery.
