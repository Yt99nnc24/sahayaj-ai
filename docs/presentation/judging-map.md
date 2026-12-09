# Judging criteria and evidence

The supplied weights sum to 100%. The panel should see a working case flow rather than a slide about scoring.

| Criterion | Weight | Pitch location | Evidence to prepare |
| --- | ---: | --- | --- |
| Innovation & Originality | 20% | Slides 3, 9 | Connected case, branch-specific intake, findings linked to original source lines. Explain the combination without claiming exclusivity. |
| Technical Implementation | 20% | Slides 7, 8 | Trace a request through Flask, ownership checks and SQLite. Explain MySQL as a target, not the current adapter. |
| Problem Relevance & Impact | 15% | Slides 2, 3, 11 | Explain repeated intake and document review. Present benefits as intended until measured. |
| Prototype / Demo | 15% | Slide 10 | One fictional case, report review, finalization and patient PDF export in the chosen build. |
| Feasibility | 10% | Slide 11 | A modular student MVP, deterministic extraction and a basic helper without paid inference. |
| Scalability | 10% | Slide 11 | Migration plan, measured query performance, private file storage and operational access controls. |
| Presentation & Q&A | 10% | Whole talk | Timed handoffs and answers grounded in code, not invented results. |
| **Total** | **100%** | | |

## Additional panel expectations

Usability: show separate role entry, actionable validation and the clinician approval boundary. Do not infer accessibility compliance from a responsive layout.

Team understanding: each presenter should explain one real implementation decision and a limitation. Agree handoffs based on actual contributions, not invented team roles.

## Code evidence

- [Workflow tests](../../tests/test_workflow.py): ownership, extraction, review gating, persistence and immutable finalized records.
- [Portal tests](../../tests/test_portals_and_legacy.py): separate portals and legacy import boundaries.
- [Expanded care tests](../../tests/test_expanded_care.py): branch routing, profile changes and assistant authorization.
- [Offline assistant tests](../../tests/test_offline_assistant.py): helper fallback and local transport contracts.

These are test definitions, not a new execution report. Record the actual command, build SHA and result when running them for an event.
