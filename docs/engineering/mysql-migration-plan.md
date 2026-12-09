# MySQL migration plan

**Status: proposed, not implemented.** MySQL is the requested future database. The runnable code still uses `sqlite3`; `SAHAYAJ_DATABASE` accepts a filesystem path, not a MySQL URL.

## Work that must precede switching

1. Introduce an explicit database adapter/transaction boundary and choose a supported MySQL driver. Keep secrets in environment configuration and out of Git.
2. Define versioned MySQL DDL. Map SQLite integer primary keys, text JSON and text timestamps deliberately. Decide character set, collation and email/alias normalization before importing data.
3. Replace SQLite-only constructs: `?` placeholders as needed by the driver, `sqlite_master`, PRAGMA calls, `INSERT OR IGNORE`, `ON CONFLICT` and `summary || ?`. Do not replace strings blindly.
4. Replace the SQLite-specific backup and table-rebuild initializer with a migration procedure. Adapt `import_legacy.py` separately; its source can remain read-only SQLite.
5. Preserve users, role-scoped email uniqueness, patient/doctor assignments, findings, audit records, aliases and legacy mappings. Move report references together with verified private report files.

## Migration rehearsal

Use synthetic data first. Export a consistent SQLite snapshot, import into a separate MySQL instance, compare row counts and identifiers, inspect JSON decoding and timestamp behavior, then exercise both roles. Do not modify the original database in place.

Acceptance must include successful review/publication, hidden patient drafts, forbidden cross-patient/cross-doctor reads, private report access, finalized-record immutability, case history and PDF export. Run applicable existing tests against the new adapter plus MySQL-specific transaction/concurrency checks. A green SQLite suite alone does not validate MySQL.

## Scale and operations

Measure actual query plans before adding indexes. Candidate lookup paths include patient/doctor case queues, case-to-report and report-to-finding relationships. Use bounded connection pools and timeouts. Keep uploads in private storage with authorized download handling. Database migration alone does not provide multi-clinic isolation or distributed throttling.

## Cutover and rollback

Quiesce writes, take verified database and report backups, import to the target, run reconciliation and permission checks, then switch only a deliberately configured build. Retain the original snapshot securely. If rollback is necessary, stop writes first and reconcile target-only changes; pointing back to an older database can otherwise lose work.

No production cutover, driver installation or data movement is performed by this document. Sources: [backend](../../backend.py), [architecture](../../ARCHITECTURE.md), [legacy importer](../../import_legacy.py).
