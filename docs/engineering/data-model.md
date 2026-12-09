# Current data model

Source: the SQLite initializer in [backend.py](../../backend.py). Schema version is set to `2`. These are current tables, not the proposed profile/consultation tables from the original pitch brief.

| Table | Responsibility | Important links and limits |
| --- | --- | --- |
| `users` | Name, email, password hash, role | Email is unique per role, not globally. |
| `clinician_profiles` | Doctor's medical branch | `user_id` references `users.id`. Missing profiles default to General / unsure in routing. |
| `cases` | Ownership, status, intake, flags, draft/final notes | Both `patient_id` and `doctor_id` reference users. Consultation notes live here. |
| `reports` | Original filename, private file reference, extraction JSON | `case_id` references cases. Files remain outside static assets. |
| `findings` | Original candidate JSON, correction and decision | `report_id` references reports. Corrections preserve the original candidate. |
| `audit` | Actor, case, action, details and timestamp | User/case IDs are recorded but not declared as foreign keys in this schema. |
| `account_aliases` | Role-scoped login aliases | `user_id` references users; alias/role pairs are unique. |
| `legacy_imports` | Source/entity/legacy-ID mapping | Source, entity and legacy ID are unique together; `new_id` is an application mapping, not a declared foreign key. |
| `schema_version` | Initializer's schema marker | The initializer is not a general migration framework. |

```mermaid
erDiagram
    users ||--o| clinician_profiles : profile
    users ||--o{ cases : patient_or_assigned_doctor
    users ||--o{ account_aliases : login_aliases
    cases ||--o{ reports : documents
    reports ||--o{ findings : extracted_candidates
```

The diagram describes intended cardinalities; it does not imply stronger `NOT NULL` constraints than the DDL implements. SQLite connections enable foreign keys, but the database has no tenant/clinic ID, database-role policies or clinical credential verification.

## Storage boundary

Intake, flags, extraction and original findings use serialized JSON in text columns. Dates are stored as ISO-style text. Report bytes live on the private filesystem; `reports.stored` holds the location and is removed from the case-detail API response.

Preserve IDs, raw evidence, review decisions, timestamps and relative report ownership during any migration. See the [MySQL migration plan](mysql-migration-plan.md).
