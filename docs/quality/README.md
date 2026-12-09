# Demo and release checks

Use this folder to prepare a demonstration and record what was actually checked. The checklists are proposed verification procedures, not a claim of new test passes.

- [Timed rehearsal](rehearsal.md)
- [Acceptance checklist](acceptance-checklist.md)
- [Accessibility and usability checklist](accessibility-checklist.md)
- [Release and performance gates](release-gates.md)

Start with the existing [setup instructions](../../README.md) and [demo guide](../../DEMO_GUIDE.md). Prefer `start-demo.cmd` and port 5015 for one consistent synthetic session. The root guide also describes a direct port-5000 route; do not switch databases or ports mid-demo without checking where the accounts and case live.

For each rehearsal, record commit SHA, OS/browser, database path (without exposing personal filesystem details publicly), assistant mode, OCR availability, command output and outstanding failures. Preserve only synthetic screenshots and logs in shared materials.

The existing automated suite covers synthetic server workflows. Browser usability, actual local-model behavior, microphone permissions and projector readability need separate observation. This documentation does not certify accessibility, clinical safety, privacy compliance or hospital readiness.
