# December 2026 source inventory check (no rebuild)

On 2026-12-20 every source URL locked by the published November 9 snapshot
(`releases/2026-11-09/source-lock.json`: 111 available source/cycle files, 9
expected-absent URLs, 7 header files) was re-checked against the lock. **No
database was rebuilt and nothing was published**; this directory is the
evidence for that decision.

All files on fec.gov reported rolling `Last-Modified` dates of December 13/20,
2026 — the bulk files are re-generated server-side, so `Last-Modified` alone is
never treated as evidence of content change here. Identity was established
instead by exact byte size, streamed SHA-256 of bounded downloads, ZIP
member inventories, parsed logical-record counts, and (where counts could not
separate packaging from content) the release's own typed-multiset fingerprint
algorithm under DuckDB 1.5.5.

## Method

1. **HEAD sweep** (`head-inventory-2026-12-20.json`): size/ETag/Last-Modified
   for all 127 locked URLs. 100 of 118 available files match the locked byte
   size exactly; 18 differ; all 9 expected-absent URLs still return 404.
2. **Bounded downloads** (`changed-files-diff-2026-12-20.json`): every
   2026-cycle file and every size-changed file at or under this run's 2 GiB
   per-download cap was fetched with the `stage_2026.py` pattern
   (HEAD → size cap → streamed SHA-256 → re-HEAD identity), its ZIP members
   inventoried, and its logical records counted with the repository's CSV
   conventions (pipe/comma framing, `"` quote and escape, empty-record skip,
   empty terminal-field trim).
3. **Ranged central-directory reads** (`cd-*.json`): `indiv22.zip` (5.22 GB),
   `indiv24.zip` (4.24 GB) and `indiv26.zip` (2.73 GB) exceed the cap, so only
   their ZIP central directories were read via HTTP Range (~260 KiB each)
   to obtain member names/sizes/CRC32s.
4. **Member diff** (`indiv22-member-diff-2026-12-20.json`): the lock records
   per-member sizes/CRCs for the 34 `indiv22` date shards; the current ZIP was
   diffed against them.
5. **Typed fingerprint** (`oppexp22-fingerprint-2026-12-20.json`):
   `oppexp22.zip` changed bytes but kept an identical record count, so the
   current member was parsed and typed exactly as the pipeline does and its
   full typed-row multiset fingerprint (DuckDB 1.5.5, the
   `releases/2026-11-09/verify_snapshot.py` algorithm) was compared with the
   locked 2022 `operating_expenditures` fingerprint.
6. **Headers** (`headers-check-2026-12-20.json`): all 7 header files
   re-downloaded and SHA-256-compared.

## Verdicts (`sources-inventory-2026-12-20.json`)

| Verdict | Files | Notes |
|---|---:|---|
| unchanged-verified | 7 | all header files, SHA-256 equal to lock |
| probably-unchanged | 93 | byte size exactly equals the lock (every 2004–2020 partition; ccl/cn/cm 2004–2024; standalone CSVs 2010–2024); not re-hashed |
| packaging-only | 1 | `oppexp22.zip`: ZIP bytes differ (+2,648), record count and full typed multiset exactly equal to the published partition |
| rows-changed | 16 | all ten 2026 partitions plus 2022/2024 corrections (below) |
| changed-content-likely | 1 | `indiv24.zip`: identity changed (−1,791,374 bytes); lock has no member inventory to exclude packaging-only, but all three sibling 2024 transaction files show small row corrections |
| absent-confirmed | 9 | pre-2010 standalone URLs still 404 |

Measured parsed-record deltas vs the lock's loader rows:

* 2026 cycle (live): `oppexp26` +192,821; `oth26` +435,051; `pas226` +21,971;
  `independent_expenditure_2026` +997 raw (+855 vs strict rows);
  `cm26` +198; `cn26` +121; `ccl26` +83; `CommunicationCosts_2026` +35;
  `ElectioneeringComm_2026` −2; `indiv26.zip` grew +228,116,598 compressed
  bytes (over the download cap; members recorded).
* 2022/2024 corrections: `pas222` +55; `pas224` +18; `oppexp24` +22;
  `oth22` −2; `oth24` −32; `indiv22` changed in 3 of 34 date shards
  (−32 B, −14 B, and `invalid_dates` 979→971 B) and its previously truncated
  root member is now 12,076,605,524 bytes uncompressed; 0/34 shard CRCs match
  even at identical sizes, consistent with regeneration/reordering.

## Decision

Parsed rows changed, so a refresh of the changed cycle partitions (2022, 2024,
2026) is warranted. It was **not executed in this run** because the three
individual-contribution ZIPs required for it (5.22/4.24/2.73 GB) exceed the
run's 2 GiB bounded-download cap, and a partition rebuild additionally needs
the 21.16 GiB published baseline plus a comparable output artifact, exceeding
the run's 25 GB disk budget. The published November 9 snapshot remains the
current release and is immutable at its pinned revision; this inventory is the
starting point for the next audited rebuild.

Do not treat `sha256`/CRC values recorded here as a new source lock: only an
actual rebuild freezes a new edition.
