# Diverging Changes from Upstream OSIDB

This document tracks all Lightwell-specific schema and behavior changes
relative to the upstream [RedHatProductSecurity/osidb](https://github.com/RedHatProductSecurity/osidb) repository.

## 2026-07-07: Flaw.vulnerability_id & Affect.cid

Migration: `0239_flaw_vulnerability_id_affect_cid`

- Added `Flaw.vulnerability_id` (VARCHAR 255, optional, nullable) — a vulnerability
  identifier separate from the internal UUID and CVE ID.
- Added `Affect.cid` (array of VARCHAR 1000, defaults to empty list) — customer IDs
  associated with each affect, used to calculate tracker priority.
