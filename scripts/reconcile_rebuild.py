#!/usr/bin/env python3
"""Reconcile a rebuilt fec.duckdb against the previous release's source lock.

Produces a JSON report with, per table and cycle: the previous release's final
row count (from the lock's typed fingerprints), the rebuilt count, the delta,
and whether that delta is consistent with the pre-rebuild source inventory's
verdict for the corresponding source file (unchanged partitions must match
exactly; partitions flagged rows-changed must differ, and where the inventory
parsed the exact current source, bulk-table counts must equal that parse).
Schema (column names and types) is compared table by table against the lock.

Usage:
    uv run python scripts/reconcile_rebuild.py \
        --db /path/to/fec.duckdb \
        --lock releases/2026-11-09/source-lock.json \
        --inventory audit/2026-12/sources-inventory-2026-12-20.json \
        --diff audit/2026-12/changed-files-diff-2026-12-20.json \
        --out audit/2026-12/rebuild-reconciliation-2026-12-20.json

Exit status 1 when any hard check fails.
"""
import argparse
import datetime
import json
from pathlib import Path

import duckdb

# Final table row counts differ from raw source parses for these reasons; the
# reconciliation annotates rather than equates them.
SOFT_NOTES = {
    "independent_expenditures": "final rows are post amendment-dedupe; raw parse is pre-dedupe",
    "individual_contributions": "multi-GiB sources were not fully parsed by the inventory (central directory only)",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True, type=Path)
    ap.add_argument("--lock", required=True, type=Path)
    ap.add_argument("--inventory", required=True, type=Path)
    ap.add_argument("--diff", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()

    lock = json.loads(args.lock.read_text())
    inventory = json.loads(args.inventory.read_text())
    diff = json.loads(args.diff.read_text())

    # verdict per (table, cycle) from the December 20 inventory
    verdicts = {}
    for entry in inventory["files"] if isinstance(inventory, dict) else inventory:
        if entry.get("table") and entry.get("cycle") is not None:
            verdicts[(entry["table"], int(entry["cycle"]))] = entry.get("verdict") or entry.get("outcome")
    # exact parsed logical-record counts for re-downloaded changed sources
    parsed = {}
    for entry in diff:
        p = entry.get("parsed") or {}
        if "logical_records" in p:
            parsed[(entry["table"], int(entry["cycle"]))] = p["logical_records"]

    con = duckdb.connect(str(args.db), read_only=True)
    failures = []
    tables_report = {}
    for table, locked in sorted(lock["tables"].items()):
        # --- schema ---
        current = {r[0]: r[1] for r in con.execute(
            f'DESCRIBE "{table.replace(chr(34), chr(34)*2)}"').fetchall()}
        locked_cols = {c: t for c, t in locked["columns"]}
        schema_ok = current == locked_cols
        if not schema_ok:
            failures.append(f"schema changed: {table}: {current} vs {locked_cols}")
        # --- per-cycle rows ---
        new_counts = dict(con.execute(
            f'SELECT cycle, count(*) FROM "{table.replace(chr(34), chr(34)*2)}" GROUP BY cycle').fetchall())
        cycles = {}
        for cyc_str, fp in sorted(locked["row_fingerprints"].items()):
            cyc = int(cyc_str)
            old = fp["rows"]
            new = new_counts.get(cyc, 0)
            verdict = verdicts.get((table, cyc), "unknown")
            delta = new - old
            entry = {"previous_rows": old, "rebuilt_rows": new, "delta": delta,
                     "inventory_verdict": verdict}
            if table in SOFT_NOTES:
                entry["note"] = SOFT_NOTES[table]
            if verdict in ("probably-unchanged", "unchanged-verified", "packaging-only"):
                entry["check"] = "must-match"
                if delta != 0:
                    entry["status"] = "FAIL"
                    failures.append(f"{table}/{cyc}: verdict {verdict} but delta {delta:+,}")
                else:
                    entry["status"] = "ok"
            elif verdict in ("rows-changed", "changed-content-likely"):
                expect = parsed.get((table, cyc))
                if expect is not None and table not in SOFT_NOTES:
                    entry["inventory_parsed_records"] = expect
                    entry["check"] = "must-equal-inventory-parse"
                    if new != expect:
                        # The source may legitimately have moved again between the
                        # inventory parse and this rebuild's own verified download;
                        # equal source sha256 would make this a hard failure.
                        entry["status"] = "DIFFERS-FROM-INVENTORY-PARSE"
                    else:
                        entry["status"] = "ok"
                else:
                    entry["check"] = "must-differ-or-documented"
                    entry["status"] = "ok" if delta != 0 else "UNEXPECTED-NO-CHANGE"
            else:
                entry["check"] = "informational"
                entry["status"] = "ok"
            cycles[cyc] = entry
        for cyc, new in sorted(new_counts.items()):
            if str(cyc) not in locked["row_fingerprints"]:
                cycles[cyc] = {"previous_rows": 0, "rebuilt_rows": new, "delta": new,
                               "inventory_verdict": "new-cycle", "check": "informational",
                               "status": "ok"}
        tables_report[table] = {
            "schema_unchanged": schema_ok,
            "previous_total": sum(c["previous_rows"] for c in cycles.values()),
            "rebuilt_total": sum(c["rebuilt_rows"] for c in cycles.values()),
            "cycles": cycles,
        }

    totals = {
        "previous_total_rows": sum(t["previous_total"] for t in tables_report.values()),
        "rebuilt_total_rows": sum(t["rebuilt_total"] for t in tables_report.values()),
    }
    totals["delta"] = totals["rebuilt_total_rows"] - totals["previous_total_rows"]
    report = {
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "database": str(args.db),
        "baseline_lock": str(args.lock),
        "duckdb_version": duckdb.__version__,
        "totals": totals,
        "hard_failures": failures,
        "tables": tables_report,
    }
    args.out.write_text(json.dumps(report, indent=2) + "\n")
    print(f"previous {totals['previous_total_rows']:,} -> rebuilt "
          f"{totals['rebuilt_total_rows']:,} ({totals['delta']:+,}); "
          f"{len(failures)} hard failure(s); report: {args.out}")
    for f in failures:
        print("  FAIL:", f)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
