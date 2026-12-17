# Holding a stop

## What a stop presents

- **Intake** presents your questions in one round (on intent, scope, context and the choices already visible), or, with none, what you understood the task to be and what you will do.
- **Any other checkpoint** leads with the artifact: what changed and where to read it. Then it gives the decision log's rows not yet presented, as a numbered table with the answer taken in each, so the developer can overturn one by its number. Then the review record: each wave's findings and triage's rulings, and every fix applied. Leading with the artifact keeps the findings from framing the developer's one read of it.
- **An immediate stop or an escalation stop**, and a checkpoint that a loop's escalation goes to, leads with its own reason (the escalation: the wave it reached and the accepted findings left unapplied), then the rest as above.
- **For a loop's last wave**, the record names the parts of the change its reviewers read most closely, and offers the developer their raw reports to spot-check, since a clean pass from a delegated inspector is only as good as what it read.

During a review loop, a question put to the developer (a fork under every-phase, say) leads with the finding and gives only the context needed to answer it.

## The decision log

The decision log is `tmp/review-waves/<component>/decisions.md`.
- Each slice starts under its own heading, which names the cadence read at intake.
- Each default is a row of a table: the question, the options, the answer taken, why, and the cost of reversing it. Rows are numbered once within the slice and keep their numbers.
- The log also holds each question put to the developer at a checkpoint, with the answer; any cadence the developer asks for during the slice; and, under every-phase, each fork and question put to the developer with your recommended reading or answer and the developer's ruling, so the cadences can be judged by how often the developer departs from the recommendation.
- When you hold a checkpoint, add a line under the table naming it, the rows it presented and the developer's ruling on each, so a resumed session can tell what has been shown and ruled.
