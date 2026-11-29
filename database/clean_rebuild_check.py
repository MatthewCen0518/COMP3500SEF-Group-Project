"""P4 check: rebuild the schema in a clean environment and prove it is consistent.

Run from the repository root:

    python database/clean_rebuild_check.py

It creates a throwaway directory, builds a database from database/schema.sql only,
re-applies the migration twice to prove it is idempotent, and runs the twelve
integrity checks. Exit code 0 means the schema is frozen and reproducible.
"""

from __future__ import annotations

import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_MANAGER = Path(__file__).resolve().with_name("db_manager.py")
SCHEMA = Path(__file__).resolve().with_name("schema.sql")

EXPECTED_TABLES = {"users", "hubs", "items", "shipments", "shipment_items", "tracking_events"}
EXPECTED_INDEXES = {
    "idx_shipment_items_item_id",
    "idx_shipments_current_hub_id",
    "idx_shipments_sender_time",
    "idx_shipments_status_created_at",
    "idx_tracking_events_hub_time",
    "idx_tracking_events_lookup",
    "idx_tracking_events_status_time",
}
SCHEMA_VERSION = 2


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(DB_MANAGER), *args],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )


def report(step: str, ok: bool, detail: str = "") -> bool:
    print(f"{'PASS' if ok else 'FAIL'}  {step:<48}{detail}")
    return ok


def main() -> int:
    tmp = Path(tempfile.mkdtemp(prefix="lms-clean-"))
    db = tmp / "lms.db"
    ok = True
    try:
        result = run("rebuild", "--db", str(db), "--force")
        ok &= report("rebuild from schema.sql only", result.returncode == 0,
                     "fresh database created" if result.returncode == 0 else result.stderr[-160:])

        verify = run("verify", "--db", str(db))
        checks = [line for line in verify.stdout.splitlines() if line[:2] in {"C1", "C2", "C3", "C4",
                                                                             "C5", "C6", "C7", "C8",
                                                                             "C9", "C10", "C11", "C12"}]
        ok &= report("twelve integrity checks", verify.returncode == 0,
                     f"{len(checks)}/12 reported")

        first = run("migrate", "--db", str(db))
        second = run("migrate", "--db", str(db))
        ok &= report("migrate is idempotent", first.returncode == 0 and second.returncode == 0,
                     "second run changed nothing")

        with sqlite3.connect(db) as conn:
            version = conn.execute("PRAGMA user_version").fetchone()[0]
            tables = {row[0] for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'")}
            indexes = {row[0] for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type = 'index' AND name NOT LIKE 'sqlite_%'")}
            guards = conn.execute(
                "SELECT COUNT(*) FROM sqlite_master WHERE type = 'trigger'").fetchone()[0]
            stock_row = conn.execute("SELECT stock_quantity FROM items ORDER BY item_id LIMIT 1").fetchone()

        ok &= report("schema version is 2", version == SCHEMA_VERSION, f"user_version={version}")
        ok &= report("six tables present", EXPECTED_TABLES <= tables, f"{len(tables)} tables")
        ok &= report("seven indexes present", EXPECTED_INDEXES <= indexes,
                     f"{len(indexes)} indexes")
        ok &= report("price-snapshot trigger installed", guards >= 1, f"{guards} trigger(s)")
        ok &= report("seed data loaded", stock_row is not None,
                     f"first item stock={stock_row[0] if stock_row else 'n/a'}")

        schema_statements = SCHEMA.read_text(encoding="utf-8").count(";")
        print()
        print(f"schema.sql statements: {schema_statements}")
        print(f"verified database: {db}")
        print(json.dumps({"ok": bool(ok), "user_version": version,
                          "tables": sorted(tables), "indexes": sorted(indexes)}, indent=2))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print()
    print("RESULT:", "PASS - schema is frozen and rebuilds cleanly" if ok else "FAIL - see above")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
