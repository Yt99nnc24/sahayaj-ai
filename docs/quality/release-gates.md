# Release and performance gates

The current application is a local student prototype. A successful demo is not permission to host real medical records publicly. The following gates describe future verification, not completed work.

## Local demonstration gate

Use synthetic accounts and documents, one known database and one tested build. Keep the Flask server bound to loopback. Check dependencies, report extraction behavior, finalization and patient export before the event. Keep actual invitation codes, `.env`, databases, session keys and private files outside Git.

## Measured performance plan

Use synthetic fixtures in an isolated environment. Agree target latency, concurrent users, data volume and hardware before measuring; this document does not invent benchmark results or promise a load capacity.

Measure at least case-queue reads, case detail with multiple reports, draft save/finalization, export and upload/extraction. Report sample size, errors and median/tail latency rather than one best request. Separate PDF/OCR time and optional local-model time from ordinary database requests.

Inspect query plans before adding indexes. Test connection pools and timeouts after a MySQL adapter exists. Do not use SQLite results to claim MySQL capacity. Recheck authorization under concurrent requests and avoid load tests against personal records or shared production systems.

## Before broader deployment

- Verified clinician identity and record-access policy, including any clinic/tenant separation.
- HTTPS, secure cookies, a managed WSGI deployment and secret management.
- Private file storage, malware/file validation strategy and authorized downloads.
- Tested backups and restore of both database rows and report files.
- Shared throttling for multiple workers, access auditing and operational monitoring.
- Clear retention/deletion responsibilities, incident response and operator-specific privacy notices.
- Evaluation of extraction errors, local-model limitations and any proposed clinical assistance.

Keep deterministic review cues separate from validated clinical triage. Preserve original evidence and clinician approval during future integration. A migration or model upgrade requires renewed regression checks, not just a revised pitch slide.

Sources: [deployment limits](../../README.md), [architecture](../../ARCHITECTURE.md), [offline assistant boundaries](../../OFFLINE_AI.md), [policy preparation](../../POLICY_NOTES.md).
