# Rehearsal and Q&A

## One consistent demo

Install dependencies using the [README](../../README.md). Start `start-demo.cmd` and use `http://127.0.0.1:5015/` throughout. It selects `instance/demo.db`. Use the fictional accounts documented in the README, initially in **General / unsure**. If testing another branch, change the doctor's profile first and choose that branch in intake.

Rehearse the complete flow before reducing it for the live slot:

1. Open the common welcome page and choose Patient.
2. Sign in, submit fictional symptoms/history and upload `demo/synthetic-report.pdf` before doctor review begins.
3. Note the case ID, refresh to check persistence, then sign out.
4. Choose Doctor, sign in, open the same case and review original sources and every finding.
5. Save draft notes. Confirm the patient cannot yet see draft assessment/recommendations.
6. Enter explicitly fictional assessment/advice, acknowledge evidence/flags, and finalize.
7. Return as the patient. Show the completed record and consultation PDF.

Use only verified steps live. Record failures instead of narrating an intended state as a successful result. The [full demo guide](../../DEMO_GUIDE.md) explains the evidence decisions.

## Suggested time budget

| Segment | Time |
| --- | ---: |
| Problem and users | 55 seconds |
| Connected portals and journey | 75 seconds |
| Architecture and database choice | 55 seconds |
| Demonstration | 80 seconds |
| USP, impact and next steps | 65 seconds |
| Closing | 20 seconds |
| **Total** | **5 minutes 50 seconds** |

This is a proposed rehearsal budget, not an observed delivery time. Leave room for transitions within the 5–7 minute slot.

## Questions to practice

- **Is MySQL running?** No. The inspected backend uses SQLite. MySQL requires the adapter and migration work described in the project plan.
- **What does AI do today?** The bundled helper gives limited rule-based guidance. Optional downloaded Ollama inference is separate. Neither changes or finalizes a consultation.
- **What is different about the project?** Explain the connected review path, department configuration and original-source verification. Avoid unsupported market exclusivity claims.
- **How are doctors verified?** Signup uses an invitation code today, not professional-license verification.
- **How will you measure impact?** Propose synthetic usability tasks, completion rate, time to find intake, task errors and authorization checks. Do not invent clinical outcomes.
- **What if the network fails?** Basic typed assistance and the local workflow can be demonstrated locally; initial model installation needs internet and browser dictation may use vendor services.

Each team member should explain a real contribution and one limitation. If the app fails, show genuine captures of the same tested build and explain the failure plainly.
