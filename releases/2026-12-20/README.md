# December 20, 2026 release

A full from-source rebuild of `fec.duckdb` (cycles 2004–2026) from the FEC
bulk files as retrieved on 2026-12-20 (UTC), published to
[Nason/fec-database](https://huggingface.co/datasets/Nason/fec-database) as an
exact-identity verified release (datapond-build 0.1.5 `publish_release`: the
database, `DICTIONARY.md` and `release-manifest.json` land in one data commit,
the card is pinned to that commit, and every published file is verified at the
final revision — LFS SHA-256 for the database, git blob OIDs for the rest).

## Files

- `source-manifest.json` — every consumed source file (111 data files + 7
  header files; 9 pre-2010 standalone URLs are expected absent) with URL,
  byte size, streamed SHA-256, ETag/Last-Modified and retrieval time, plus
  loaded logical-record counts. Durable per-ZIP load receipts (preflight and
  load framing, CRC verification, quarantine accounting) were retained by the
  build.
- `rebuild-reconciliation.json` — per table and cycle: the November 9
  release's row count (from `releases/2026-11-09/source-lock.json` typed
  fingerprints), this rebuild's count, the delta, and consistency with the
  pre-rebuild source inventory (`audit/2026-12/`). Zero hard failures:
  every partition whose source was unchanged reproduces the previous release
  exactly, and every differing partition corresponds to a source the
  inventory flagged as changed.
- `release-manifest.json` — the verified copy of the published release
  manifest, including the `verified` block (revisions, per-file verification
  methods, pinned URLs).

## Row changes vs the November 9 release

360,160,461 → 364,357,436 rows (+4,196,975). Headlines: the live 2026 cycle
grew (`individual_contributions` +3,506,090; `committee_to_committee`
+456,129; `operating_expenditures` +207,893; `committee_contributions`
+26,241; plus small candidate/committee master updates), and FEC issued small
2022/2024 corrections (`committee_contributions` +55/+18;
`committee_to_committee` −2/−32; `operating_expenditures` 2024 +22;
`individual_contributions` 2024 −46; the regenerated 2022 individual file
kept its row count). Three 2026 sources (`pas226`, `oth26`, `oppexp26`) were
regenerated upstream between the morning inventory and this build's verified
download, so their counts slightly exceed the inventory's parse, in the same
direction.

Standalone CSV tables (`independent_expenditures`,
`electioneering_communications`, `communication_costs`) are parsed strictly
by the builder as of this release (every logical record kept; trailing
all-empty spillover trimmed; short records padded; other malformations stop
the build), matching the semantics the published November 9 partitions were
built with. Strict per-cycle counts reproduce the November lock exactly on
all size-unchanged partitions, including post-amendment-dedupe
`independent_expenditures` totals.

## Use restrictions

Underlying FEC records are public domain for copyright purposes; contributor
names and addresses may not be sold or used commercially or to solicit
contributions/donations
([FEC guidance](https://www.fec.gov/updates/sale-or-use-contributor-information/)).
