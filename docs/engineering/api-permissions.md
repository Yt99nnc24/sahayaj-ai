# API permissions

Source: [backend.py](../../backend.py). Fetch `GET /api/session` to obtain a CSRF token. Every POST, PUT and DELETE request requires `X-CSRF-Token`, including signup, login and logout. Login rotates the token; clients must use the returned token or fetch the session again.

| Method and route | Actor | Boundary |
| --- | --- | --- |
| `GET /api/session` | Public | Returns session, CSRF and supported branch/language settings. |
| `POST /api/register` | Public, with CSRF | Doctor registration also requires the configured invitation code. |
| `POST /api/patient/login` | Public, with CSRF | Selects patient-role credentials. |
| `POST /api/doctor/login` | Public, with CSRF | Selects doctor-role credentials. |
| `POST /api/login` | Public, with CSRF | Compatibility login; optional role in the request. |
| `POST /api/logout` | Session with CSRF token | Clears the session. It has no separate login decorator. |
| `PUT /api/profile` | Signed-in user | Updates own name; only doctors can set a supported medical branch. |
| `GET /api/cases` | Signed-in user | Patient sees own cases; doctor sees assigned cases. |
| `POST /api/cases` | Patient | Assigns the first registered doctor in the requested branch; no cross-branch fallback. |
| `GET /api/cases/<cid>` | Owner/assigned doctor | Patient draft notes are redacted until completion. |
| `POST /api/cases/<cid>/reports` | Patient owner | Uploads lock after review begins or completion. |
| `GET /api/reports/<rid>` | Owner/assigned doctor | Checks the report's parent case before serving the private file. |
| `PUT /api/findings/<fid>` | Assigned doctor | Accepts, rejects or corrects evidence; completed cases reject edits. |
| `PUT /api/cases/<cid>/review` | Assigned doctor | Saves draft or attempts gated finalization. |
| `GET /api/cases/<cid>/export` | Owner/assigned doctor | Requires `Completed` status. |
| `POST /api/chat` | Signed-in user | Case context is doctor-only and additionally checks ownership. |

## Common failure meanings

- `401`: authentication required or invalid credentials.
- `403`: wrong role, record ownership, invitation code or CSRF failure.
- `404`: unknown case, report or finding.
- `409`: unavailable branch clinician, locked upload, completed-record edit or premature export.
- `400`: invalid form data, unsupported finding decision or unmet finalization gate.
- `413` / `415`: request size limit / unsupported or invalid document.
- `429`: in-process login or assistant throttle. This is not a distributed limiter.
- `502`: explicit local-assistant failure surfaced by the chat handler.

Role-specific portal pages add navigation checks, but server authorization must stand on its own. Relevant examples: [workflow tests](../../tests/test_workflow.py) and [expanded care tests](../../tests/test_expanded_care.py).
