# Changelog

## 2026-12-20 — Data refresh (FEC bulk files as of 2026-12-20) and strict standalone parsing

- Full from-source rebuild, cycles 2004–2026: 364,357,436 rows across 10
  tables (previously 360,160,461). The live 2026 cycle grew
  (`individual_contributions` +3,506,090, `committee_to_committee` +456,129,
  `operating_expenditures` +207,893, `committee_contributions` +26,241, plus
  candidate/committee master updates) and FEC issued small 2022/2024
  corrections. Published to Nason/fec-database as an exact-identity verified
  release; evidence in `releases/2026-12-20/` (exact source manifest,
  per-partition reconciliation against the November 9 lock — zero hard
  failures — and the verified release manifest).
- Builder: standalone CSVs (independent expenditures, electioneering,
  communication costs) are now parsed strictly instead of with
  `ignore_errors=true`, which silently dropped ragged rows (up to 11,604 per
  cycle in independent expenditures). Strict counts reproduce the November 9
  lock exactly on every size-unchanged partition.
- Builder: every download records URL, byte size, streamed SHA-256,
  ETag/Last-Modified and retrieval time in `<file>.meta.json`, embedded in
  the build manifest (headers included); per-file size allowance enforced
  (`DATAPOND_MAX_DOWNLOAD_BYTES`, default 6 GiB).
- New `scripts/build_source_manifest.py` (publishable exact source manifest
  from a build manifest) and `scripts/reconcile_rebuild.py` (per-table/cycle
  reconciliation of a rebuilt database against the previous release's source
  lock and inventory verdicts); `card.yaml` for datapond-build 0.1.5
  `publish_release`.

## 2026-12-20 — Source inventory check (no rebuild, nothing published)

- Every URL locked by the published November 9 snapshot
  (`releases/2026-11-09/source-lock.json`) was re-checked: HEAD identity for
  all 127 locked URLs, bounded streamed-SHA-256 downloads for every 2026-cycle
  file and every size-changed file under this run's 2 GiB cap, HTTP-Range
  central-directory member inventories for the three over-cap `indiv` ZIPs,
  parsed logical-record counts, and a DuckDB 1.5.5 typed-multiset fingerprint
  where counts alone could not separate packaging from content.
- All fec.gov bulk files now report rolling December 13/20 `Last-Modified`
  dates; that header is not evidence of content change for these files.
- Verdicts: 7 headers unchanged (SHA-256); 93 historical files byte-size
  identical to the lock (probably unchanged); `oppexp22.zip` packaging-only
  (ZIP bytes differ, full typed row multiset exactly equals the published
  2022 partition); 16 partitions rows-changed — all ten 2026 partitions (e.g.
  `oppexp26` +192,821 records, `oth26` +435,051, `pas226` +21,971) plus small
  2022/2024 corrections (`pas222` +55, `pas224` +18, `oppexp24` +22,
  `oth22` −2, `oth24` −32, `indiv22` 3 of 34 date shards changed and its
  previously truncated root member is repaired); `indiv24.zip` changed with
  content change likely but not member-provable (no locked member inventory).
- A refresh of the changed 2022/2024/2026 partitions is warranted but was not
  executed in this run: the three individual-contribution ZIPs
  (5.22/4.24/2.73 GB) exceed the run's 2 GiB bounded-download cap, and a
  partition rebuild additionally needs the 21.16 GiB published baseline plus a
  comparable output artifact, exceeding the run's 25 GB disk budget. The
  November 9 snapshot remains the current release. Evidence: `audit/2026-12/`.

## 2026-09-14 — Data refresh (FEC bulk files as of 2026-09-14)

- Rebuilt from the FEC bulk downloads for all 12 cycles (2004-2026). Total
  rows 347,171,337 → 354,943,430: `individual_contributions` 280,827,680,
  `committee_to_committee` 48,118,471, `operating_expenditures` 19,725,971,
  `committee_contributions` 5,304,857, `independent_expenditures` 602,587
  (74,486 superseded amendment versions removed at build time).
- The July audit's repairs are now regression checks in the build: standalone
  table dates > 85% non-null, `CALCULATED_CANDIDATE_SHARE` typed DOUBLE, one
  `v_candidate_totals` row per (cycle, committee), `v_pac_to_candidate`
  limited to 24K/24Z, conduit (24T) rows excluded from totals, and all 12
  cycles present (a silently skipped download would otherwise drop a cycle).
  A failing check aborts the build with a non-zero exit.
- DuckDB memory capped (default 6 GB, run at 4 GB / 2 threads for this build)
  with `DATAPOND_MEMORY_LIMIT` / `DATAPOND_THREADS` overrides; `continue_build.py`
  uses the same settings. File size 37.7 → 35.2 GB (insertion order no longer
  preserved, which compresses better). `publish_to_hf.py --card-only`.
- Caveats unchanged: prank filings remain (treat single contributions > $5M
  as suspect); upstream dates range from year 0677 to 9206; `CAND_ID`
  resolves for ~95-99% of rows.

## 2026-07-06 — Full refresh + data-quality audit

Rebuilt from current FEC bulk downloads (cycles 2004-2026) and repaired
after an independent SQL-verified audit.

**Data changes**
- 347,171,337 rows across 10 tables (previous published build: 339.5M).
- Cycle 2020 individual contributions complete at 69,352,160 rows.
- `independent_expenditures`: 74,030 superseded amendment versions removed —
  only the latest version of each filing is kept (2022 IE total dropped from
  $46.9B to $33.6B; remaining inflation is upstream prank filings, see
  caveats).

**Fixes**
- Standalone-table dates now parse (previously 100% NULL):
  `independent_expenditures` (DD-MON-YY), `communication_costs` (YYYYMMDD),
  `electioneering_communications` (DD-MON-YY, amounts now numeric).
- All four views rebuilt with correct money semantics: conduit rows
  (`TRANSACTION_TP = '24T'`, the ActBlue/WinRed double count worth 14-22% of
  every cycle since 2018) excluded; refunds (20Y/21Y/22Y, stored as positive
  amounts) netted out; memo rows excluded.
- `v_candidate_totals` aggregates per principal campaign committee, so
  candidates sharing a committee (Biden/Harris 2024) no longer fan out into
  double-counted rows.
- `v_pac_to_candidate` is direct contributions only (24K/24Z) — it
  previously counted independent expenditures *against* a candidate as
  support.

**Known caveats** (see the README's "How to sum money correctly")
- Upstream prank filings remain in `independent_expenditures` (e.g. a $10B
  "COMMITTEE 300" row) — treat amounts above ~$5M as suspect anywhere.
- A few thousand rows carry wild dates (years 0677-9206); clamp to the
  cycle window before bucketing.
- Recent-cycle `committee_contributions.CAND_ID` values fail to resolve to
  same-cycle candidates at 1-5% (FEC master-file churn).
