# Engineering reference

These notes describe the inspected Flask/SQLite implementation and distinguish it from the proposed MySQL direction. They complement the root [architecture](../../ARCHITECTURE.md) rather than replacing it.

- [API permissions](api-permissions.md): routes, actors and access boundaries.
- [Case lifecycle](case-lifecycle.md): actual persisted statuses and finalization gates.
- [Current data model](data-model.md): relationships and storage responsibilities.
- [MySQL migration plan](mysql-migration-plan.md): proposed work, acceptance and rollback.

## Reading order

Start with the lifecycle, follow one case into the data model, then inspect the permission checks in [backend.py](../../backend.py). Use [workflow tests](../../tests/test_workflow.py) to locate executable examples. Their existence does not mean they were run during this documentation change.

## Implementation boundary

`SAHAYAJ_DATABASE` is a SQLite file path. No MySQL driver or selectable database adapter is currently implemented. Doctor signup uses an invitation code, which does not verify professional licensing. Case routing follows the selected medical branch, not an automatic diagnosis or specialist credential check.
