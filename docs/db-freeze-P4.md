# P4 - schema freeze and clean-environment rebuild

CEN Yin Chi (Database Engineer) owns the P4 freeze for 2026-12-01 through 2026-12-06.
The deliverables are the final migration scripts and evidence that the schema
rebuilds from `database/schema.sql` alone in an empty environment.

## What "frozen" means here

`database/schema.sql` defines schema v1.2 (`PRAGMA user_version = 2`), with six tables,
seven named indexes, one trigger, one view and the seed rows. The backend applies it
when the database has version zero and contains no user-defined schema objects.
Any structural change before submission requires a new migration step in `database/db_manager.py`.
[Frozen schema.sql](https://github.com/xulanxin30-tech/COMP3500SEF-Group-Project/blob/f6df3454772baa9983199be89af0634c7d09a1ea/database/schema.sql)

## How to verify (one command, any machine)

```bash
python database/clean_rebuild_check.py
```

The script runs `db_manager.py rebuild` in a temporary directory and checks the fresh
database against the inventory below. After each of two `migrate` runs it compares the
SQL definitions, rows, AUTOINCREMENT sequences and schema version with the fresh rebuild.
It then runs `verify` and requires one passing result for each check from C1 through C12.
The command exits with 0 on success and 1 on failure.

## Transcript - 2026-11-29

```
PASS  rebuild from schema.sql in an empty directory
PASS  schema version is 2
PASS  frozen table inventory (6)
PASS  frozen index inventory (7)
PASS  frozen trigger inventory (1)
PASS  frozen view inventory (1)
PASS  seed row counts match all six tables
PASS  TECH-WM-001 starts with 120 units
PASS  both migrations preserved the schema, rows and user_version
PASS  all twelve integrity checks passed (C1-C12)
RESULT: PASS - schema is frozen and rebuilds cleanly
```

## Inventory produced by the rebuild

The seed contains three rows each in `users`, `hubs` and `items`, one in `shipments`,
and two each in `shipment_items` and `tracking_events`.

| Index | Serves |
| :--- | :--- |
| `idx_shipment_items_item_id` | lines of one product |
| `idx_shipments_current_hub_id` | parcels currently at a hub |
| `idx_shipments_sender_time` | a customer's own shipments, newest first |
| `idx_shipments_status_created_at` | filtered status lists |
| `idx_tracking_events_hub_time` | events at one hub in time order |
| `idx_tracking_events_lookup` | timeline of one shipment, with the `event_id` tie-break |
| `idx_tracking_events_status_time` | events by status over time |

`trg_shipment_items_price` copies `items.unit_price` onto an order line when the caller
omits the price. The `v_shipment_order_summary` view reports line counts, units and amounts per order.

## Why this is the P4 evidence

The transcript records a fresh v1.2 rebuild and two repeat migrations on that database.
The database regression suite also exercises upgrades from existing v1.1 data,
including duplicate order lines, rollback and ID preservation. [Database tests](../tests/test_database.py)

## Related documents

- Migration, backup, rebuild, verification and status commands. [Database guide](../database/README.md)
- Query patterns served by the seven indexes. [Index plan](index-plan.md)
- Report section 4.2 and appendix A.3 / A.11 - the same rules, in prose
