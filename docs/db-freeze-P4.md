# P4 - schema freeze and clean-environment rebuild

Owner: CEN Yin Chi (Database Engineer). Period: 2026-12-01 to 2026-12-06.
Deliverable for this task: the final migration scripts, plus proof that the schema
rebuilds from `database/schema.sql` alone in an empty environment.

## What "frozen" means here

`database/schema.sql` is the single source of truth. It is version 2 (`PRAGMA user_version = 2`),
creates six tables, seven indexes, one trigger and the seed rows, and is applied by
`backend/server.py` only when the database has no tables yet. No further structural change is
planned before submission; any late change has to come with a new migration step in
`database/db_manager.py`.

## How to verify (one command, any machine)

```bash
python database/clean_rebuild_check.py
```

The script creates a throwaway directory, builds a database from `schema.sql` only, re-applies the
migration twice to prove it is idempotent, then runs the twelve integrity checks. Exit code 0
means the schema rebuilds cleanly.

## Transcript - 2026-11-29

```
PASS  rebuild from schema.sql only                    fresh database created
PASS  twelve integrity checks                         12/12 reported
PASS  migrate is idempotent                           second run changed nothing
PASS  schema version is 2                             user_version=2
PASS  six tables present                              6 tables
PASS  seven indexes present                           7 indexes
PASS  price-snapshot trigger installed                1 trigger(s)
PASS  seed data loaded                                first item stock=120

schema.sql statements: 36
RESULT: PASS - schema is frozen and rebuilds cleanly
```

## Inventory produced by the rebuild

Tables: `users`, `hubs`, `items`, `shipments`, `shipment_items`, `tracking_events`.

Indexes:

| Index | Serves |
| :--- | :--- |
| `idx_shipment_items_item_id` | lines of one product |
| `idx_shipments_current_hub_id` | parcels currently at a hub |
| `idx_shipments_sender_time` | a customer's own shipments, newest first |
| `idx_shipments_status_created_at` | filtered status lists |
| `idx_tracking_events_hub_time` | events at one hub in time order |
| `idx_tracking_events_lookup` | timeline of one shipment, with the `event_id` tie-break |
| `idx_tracking_events_status_time` | events by status over time |

Trigger: `trg_shipment_items_price` copies `items.unit_price` onto an order line when the caller
does not supply a price.

## Why this is the P4 evidence

The task was to freeze the table structure and confirm the migration scripts rebuild it in a clean
environment. The transcript above is that confirmation: no manual step, no existing database file,
no dependency on a developer's machine. Anyone can rerun it and get the same eight lines.

## Related documents

- `database/README.md` - how to use `db_manager.py` (migrate / backup / rebuild / verify / status)
- `docs/index-plan.md` - why these seven indexes exist
- Report section 4.2 and appendix A.3 / A.11 - the same rules, in prose
