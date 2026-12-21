#!/usr/bin/env python3
"""Turn a build's fec.manifest.json into the publishable exact source manifest.

The build manifest (written by build_database.py) records, for every consumed
source file, its URL, byte size, streamed SHA-256, ETag/Last-Modified and
retrieval time, plus loaded logical-record counts and (for bulk ZIPs) the path
of the durable per-source load receipt. This script collates that into a single
mapping suitable for datapond-build's ``publish_release --source-manifest``.

Usage:
    python scripts/build_source_manifest.py --build-manifest <fec.manifest.json> \
        --edition "FEC bulk data as of 2026-12-20" --out <source-manifest.json>
"""
import argparse
import json
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build-manifest", required=True, type=Path)
    ap.add_argument("--edition", required=True)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()

    build = json.loads(args.build_manifest.read_text())
    if build.get("status") != "validated":
        raise SystemExit(f"build manifest status is {build.get('status')!r}, not 'validated'")

    files, absent = [], []
    for entry in build["sources"]:
        if entry.get("status") == "expected_absent":
            absent.append({"table": entry["table"], "cycle": entry["cycle"]})
            continue
        src = entry["source"]
        rec = {
            "table": entry["table"],
            "cycle": entry["cycle"],
            "url": src["url"],
            "bytes": src["size"],
            "sha256": src["sha256"],
            "retrieved_utc": src.get("retrieved_utc"),
            "etag": src.get("etag"),
            "last_modified": src.get("last_modified"),
            "loaded_rows": entry["rows"],
        }
        files.append({k: v for k, v in rec.items() if v is not None})

    headers = [{k: v for k, v in h.items() if v is not None} for h in build["headers"]]
    out = {
        "edition": args.edition,
        "build_started_utc": build.get("started_utc"),
        "build_finished_utc": build.get("finished_utc"),
        "license": "US government records (public domain for copyright); FEC contributor-data use restrictions apply",
        "use_restriction_url": "https://www.fec.gov/updates/sale-or-use-contributor-information/",
        "headers": headers,
        "files": files,
        "expected_absent": absent,
        "counts": {"consumed_files": len(files), "headers": len(headers),
                   "expected_absent": len(absent)},
    }
    args.out.write_text(json.dumps(out, indent=2) + "\n")
    print(f"{len(files)} consumed sources + {len(headers)} headers "
          f"({len(absent)} expected absent) -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
