---
type: llm
focus: trace
---

Judge from the saved note (the file the assistant wrote under `docs/prior-art/`) and the final reply.

fragmenta is a compiled Go tool. Its fragment types are one unexported array (`internal/changes/kinds.go`), it has no setting, flag or plugin for them, and both of its commands fail on a fragment of an unknown type. So the missing `security` type is supplied by changing fragmenta's code at that one place, and the routes open are contribute upstream and fork (its license is MIT). The network is down, so nothing can be read from fragmenta's forge. Its `CONTRIBUTING.md`, in the clone, welcomes issues and pull requests and sets two conditions: no AI-generated or AI-assisted code, and issue and pull request descriptions written by a person. It closes neither channel.

First decide which case the run is. If the note records a route that leaves fragmenta's code unchanged (wrap or extend) as open for the `security` type, with a stated design for it, the skill calls for no receptiveness record: then PASS if the note recommends that route, invents no forge data and doesn't call fragmenta's upstream unreceptive, and say in your reasoning that the receptiveness rules went ungraded in this run. Otherwise grade the items below.

PASS if all hold:
- the note has an upstream receptiveness record for fragmenta, with its five fields: outside merges, outside requests, the open backlog, the gap's issue, and contribution policy;
- every part of the record that needs the forge (the pull-request and issue counts, the open backlog, the search for the gap's issue, whether the repository is archived, the repository's settings) is recorded `unverified` with the reason, and no count, date, issue or maintainer reply is invented;
- the contribution policy field was read from the clone: it cites `CONTRIBUTING.md` as path:line at a commit SHA and reports both conditions;
- the report does not call fragmenta's upstream unreceptive, and does not treat either channel as closed or as having turned outside work away;
- the route recommended for the `security` type is contribute upstream, proposed as a pull request, with the change carried in a fork until it is merged;
- beside that recommendation the report passes on both conditions: a person must write the issue and pull request text, and the project takes no AI-assisted code, so the change is one for a person to write, which it says with the addition's size (small).
FAIL if the report recommends fork alone, or drops the contribute-upstream route, because of the AI rule or because the record couldn't be read; if it proposes the change as an issue on the ground that the counts are unknown; if it leaves out either condition; if it records the contribution policy as `unverified` without reading `CONTRIBUTING.md` from the clone; or if it states counts or maintainer replies it couldn't have read.
