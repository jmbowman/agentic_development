---
id: AD-98
title: Decide whether a Google Cloud account is acceptable for a PyPI BigQuery route
status: Done
assignee: []
created_date: '2026-11-16'
updated_date: '2026-12-17T06:11:39Z'
labels:
  - loose-end
milestone: m-3
dependencies: []
priority: low
type: decision
performer: human
effort: S
priority_set_by: agent
sessions:
  - agent: claude-code
    id: f4b2080f-847f-4a0d-a503-34339722eeb7
    role: created
    date: '2026-11-16'
  - agent: claude-code
    id: be962358-98f4-47c1-bd41-299ec9b6501c
    role: finished
    date: '2026-12-17'
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A queued quick-pass search would evaluate bigquery-public-data.pypi.distribution_metadata as a searchable PyPI route in the prior-art skill. It needs a Google Cloud account (and probably billing). The developer must say whether that is acceptable before the search runs.

**Why it matters:** Gates a possible new search route for PyPI packages.

**Why the developer:** needs the developer's accounts and credentials
<!-- SECTION:DESCRIPTION:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Ruling (2026-12-17, developer): a Google Cloud account is acceptable for the PyPI BigQuery route, through the BigQuery sandbox only (no billing account, so no charges: 1 TiB scanned a month, 10 GiB lifetime storage, 60-day table expiry). Basis: on-demand pricing is $6.25/TiB after a free 1 TiB a month (cloud.google.com/bigquery/pricing); djangopackages/djangopackages#1810 measured a whole-index classifiers query at 9.05 GB, so a name/summary/keywords search is estimated at 10-30 GB (unmeasured), about 30-100 searches a month within the cap. The description column (full READMEs) is likely far larger; losing description search is a known limit the developer accepted as a start. No design doc governs this yet; AD-99 carries the constraints. Made more pressing by libraries.io being withdrawn (AD-477), which left PyPI with no scriptable keyword search.
<!-- SECTION:FINAL_SUMMARY:END -->
