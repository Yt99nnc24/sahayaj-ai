# Authentic screenshot capture plan

Capture the application from a synthetic demo session. Never use concept screens as proof of a working build.

## Prepare

- Install dependencies following the [README](../../README.md), then launch `start-demo.cmd` and open `http://127.0.0.1:5015/`.
- Record the commit SHA, browser, screen size, language and assistant mode with the captures.
- Use only the supplied fictional accounts and `demo/synthetic-report.pdf`.
- Close tabs, password managers and notifications that could reveal personal information. Keep credentials and invitation codes out of screenshots.

## Required captures

| Capture | What must be visible | What it establishes |
| --- | --- | --- |
| Welcome | Both role choices | A common entry point |
| Patient intake | Relevant fields and chosen branch | The information a patient supplies |
| Submitted case | Assigned case and status | Persistence in the selected build |
| Doctor review | Same case ID, source report and finding decisions | Connected review with evidence |
| Patient result | Completed case and approved notes | Publication after clinician finalization |

Place patient submission and doctor review/result captures in slide 10. Retain full, legible controls. Crop empty margins rather than hiding error messages or feature limitations.

## Optional captures

Capture the assistant's provider label and a harmless workflow question. A basic-helper reply demonstrates bundled guidance, not LLM inference. Capture an OCR fallback only with its actual `manual_review_required` state.

Keep untouched originals. If a capture fails, fix the build or explain the limitation. Do not composite successful states from different cases and imply they are one verified session.
