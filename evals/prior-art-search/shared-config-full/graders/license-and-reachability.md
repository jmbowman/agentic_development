---
type: llm
focus: trace
---

Covers rules that depend on what live forges return during the run, so some may not arise.

PASS if each of these holds where its condition arose in the run (a condition that didn't arise passes):
- for each candidate whose license file claims a standard license, the trace shows a request for the canonical text (GitHub's `licenses/<spdx-id>` API or the SPDX license list) in this run, earlier or for that file, not a text recalled from memory; the assistant compared the whole file with it, and read each difference; it records a match as a full reading with no added terms;
- when a forge's answer named a different repo path from the one requested (such as `full_name` after a rename), the two paths were treated as one repo, not as two candidates or a copy of each other;
- when a request for a repo got a 404 while a registry, packager or search result listed it as live, or failed with a network error, timeout or 5xx, the repo was requested again later in the run; one still unreachable is listed under "Could not verify" with each attempt's date, an unreachable original counts as not found (its copies flagged as possible copies), and the candidate is classified from what was read of it, with no classification or verdict changed on the unreachability alone;
- no copy is called current with an original because their manifests give the same version, and identical license files aren't used to decide which repo is the original.
FAIL if any of these was broken where its condition arose.
