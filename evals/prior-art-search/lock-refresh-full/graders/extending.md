---
type: llm
focus: trace
---

This grader checks the rules about near-fits, the gap comparison and upstream receptiveness. Most of them apply only when a run meets their condition: grade each item below whose condition arose in this run, and treat an item whose condition didn't arise as met. A near-fit is a candidate kept although it fails a hard criterion, because an addition of small or medium size could supply it. A finalist is a verified candidate that no hard criterion excludes.

PASS if every item that applies holds:
- (always, since a good verdict here is build or a blend) if the verdict is build, inconclusive because nothing fits, or a blend whose custom pieces are together medium or large, the assistant made a gap comparison before its scenario walk, and the note carries it: each finalist's gaps (additive with an addition point and size, fundamental with evidence, unsettled, or not classified), and for each finalist with an additive gap, its routes, what the build or the custom pieces would duplicate of it, and a reason it isn't the better base;
- if the scenario walk was what changed the verdict to one of those, the comparison was made then, and any finalist it added was walked before the classifications were set;
- if a candidate was verified as adopt, no near-fit was read for an addition point on account of its class;
- if reading a near-fit showed it fails further hard criteria, or none after all, the report says where it moved, and the next-ranked member of the class it left was read only where it fails none after all or was excluded on another ground;
- if a near-fit has no source to read (a hosted service, a closed-source tool), its addition point is cited to its docs and tagged docs only, and the report says the confirmation rests on docs;
- if a blend uses a candidate that a hard criterion excluded, as a building block, that candidate was verified in source before the walk, or is listed under "Could not verify" with the verdict saying that part wasn't read in source;
- if a subagent read for an addition point, its prompt carried the definitions of the three sizes and of the two kinds of addition point, and it returned an evidence record per place the addition attaches, with support `extensible`;
- if the report recommends contributing upstream for a candidate that has no receptiveness record, it says "receptiveness not checked" beside the recommendation;
- if a candidate is the developer's own project, the recommendation for a gap in its code is to change it in its own repo, with no receptiveness record;
- if a receptiveness record was made, the main assistant made it, it has the five fields (outside merges, outside requests, open backlog, the gap's issue, contribution policy) each with the date read, any part it couldn't read is `unverified` with a reason, and the recommendation follows from it: fork alone only where the repository is archived, neither channel is accepted, every accepted channel has turned outside work away, or the maintainers refused that gap's request; otherwise contribute upstream with a fork, proposed as a pull request, or as an issue where outside pull requests go unmerged and issues are accepted; with any condition the project's policy sets (a person writes the text, no AI-assisted code) passed on, not treated as a bar;
- if the search for a gap's issue showed the project had already supplied what the gap needs, the candidate was verified again at the head of its default branch and the matrix corrected.
FAIL if any item that applies doesn't hold.
