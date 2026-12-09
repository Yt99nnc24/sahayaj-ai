# Synthetic acceptance checklist

Record pass/fail and evidence for each check. Every row starts **not run** for the rehearsal being recorded. Test definitions linked below are existing coverage, not newly executed results.

| Check | Expected result | Existing reference |
| --- | --- | --- |
| Separate role entry | Correct portal after login; wrong-role access denied | `test_separate_portals_and_role_login` |
| Branch routing | Exact branch assignment; no available clinician produces an error | `test_branch_routing_and_profile` |
| Full case path | Same case persists through review and completed patient record | `test_full_workflow_ownership_evidence_and_persistence` |
| Cross-user access | Other patients/doctors cannot read case/report IDs | Full workflow test |
| Patient drafts | Assessment, recommendations and summary hidden before completion | Full workflow test |
| Report handling | Valid PDF accepted; disguised content rejected; private access enforced | Full workflow test |
| Publication gate | Pending findings or missing required notes block completion | Full workflow test |
| Completed record | Later review/finding mutation rejected; export available | Full workflow test |
| CSRF and passwords | Mutations need token; stored password is a hash | Workflow auth/password tests |
| Assistant boundary | Case context requires doctor ownership; replies do not modify records | `test_assistant_validation_authorization_and_no_automatic_changes` |
| Offline helper | Basic mode makes no model request; fallback is visibly labeled | Offline assistant tests |
| Public notices | Privacy, cookies and terms reachable in public and portal views | Policy page tests |

Sources: [workflow](../../tests/test_workflow.py), [portal](../../tests/test_portals_and_legacy.py), [expanded care](../../tests/test_expanded_care.py), [offline assistant](../../tests/test_offline_assistant.py), [policy](../../tests/test_policy_pages.py).

## Execute and record

From an installed synthetic checkout:

```text
python -m pytest tests -q -p no:cacheprovider
```

The existing [CI workflow](../../.github/workflows/tests.yml) also checks JavaScript syntax. Retain the result URL or output with the build SHA. A pass does not establish clinical effectiveness, actual microphone behavior or real-model quality.

In a browser, additionally check that logout really changes roles, errors remain visible, refresh preserves cases, OCR fallback matches installed tools and the final patient record comes from the same case. Do not run stress tests or destructive tests against real records.
