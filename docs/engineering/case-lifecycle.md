# Actual case lifecycle

The pitch's conceptual terms such as “Submitted” and “Finalized” are not all stored status strings. The current implementation persists the following values.

```mermaid
stateDiagram-v2
    [*] --> AwaitingReview: submit without flags
    [*] --> PriorityReview: submit with demonstration flags
    AwaitingReview --> InProgress: save draft
    PriorityReview --> InProgress: save draft
    AwaitingReview --> Completed: pass finalization gates
    PriorityReview --> Completed: pass finalization gates
    InProgress --> InProgress: save another draft
    InProgress --> Completed: pass finalization gates
    Completed --> [*]
```

Diagram aliases correspond to `Awaiting Review`, `Priority Review`, `In Progress` and `Completed`. `Priority Review` is an unvalidated demonstration cue, not autonomous clinical triage. The review API permits direct finalization from a waiting state when all gates pass.

## Ownership and publication

Submission assigns a doctor in the selected branch. That case retains its `patient_id` and `doctor_id`; changing the clinician's profile does not reassign existing cases. Once a review draft changes status to `In Progress`, further patient uploads return `409`.

Before completion, the patient detail response blanks `summary`, `assessment` and `recommendations`. A draft save persists those fields for clinician review. It does not publish them as patient advice.

## Finalization gates

`PUT /api/cases/<cid>/review` with `finalize: true` requires:

1. The caller is the assigned doctor.
2. No extracted finding remains `pending`.
3. Assessment and recommendations contain non-whitespace text.
4. `flags_reviewed` is truthy.

The UI asks for source/flag review. The server gate uses the acknowledgment field; it does not prove that someone physically read the source. Review is still required when extraction produces no structured findings.

Completion records the finalization time and exposes approved notes and PDF export. Later review or finding edits return `409`. There is no amendment/reopening workflow in this version.

Sources: [review and upload handlers](../../backend.py), [full workflow test](../../tests/test_workflow.py).
