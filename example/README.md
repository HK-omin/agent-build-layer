# Example: one run, from request to stop rule

This is one real run of the analyst, the builder and the reviewer, on 24 December 2026. The task is a small Python script that finds broken links in a folder of guides. No real person took part: the Claude session that ran the example also stood in for the human and made the human decisions. Each decision file says so.

**How it ended: not approved.** The script does the job on the sample guides, but the reviewer kept finding cases that the requirements covered and the script missed. After two rework rounds the stop rule ended the loop, and the stand-in human parked the script.

A few facts about the setup:
- The task serves only as an example. The requester and the guides are fictional.
- Every role ran in its own fresh Claude session, with the instruction to follow only its own skill and to stay inside this folder.
- The agents' work contains no planted mistakes. The sample guides do contain three broken links, so that the script has something to find.
- The example ran once. The process coach took no part: it came later, and one task is not a pattern.
- The [filled-in logs](logs/findings.md) date from after the run and rest on the reviews and decisions.

## The run, step by step

The list of requirements, the list of conflicts, the first handover note and the three reviews show in detail how each role works, so they are not in this repository. The table and the logs give their results. The other files still mention them by name, and `handover.md` in rework-1 means that first note.

| Step | File | What happened |
|---|---|---|
| Request | [request.md](request.md) | Tell me which links are broken before I publish. |
| Requirements | not included | Six requirements, three open choices. Two requirements rested on a measurement. The analyst marked the other four as not measured: two limits set by the requester and two hypotheses. It should have measured the hypotheses first, and did not. |
| Human | [decision-1.md](build/decision-1.md) | Approved, choices made. |
| Builder, phase 1 | not included | Two clashes settled, four questions. Nothing built yet. |
| Human | [decision-2.md](build/decision-2.md) | Questions answered. |
| Builder, phase 2 | [first version](check_links.py.v1) | Built and tested. The builder listed five doubts in its handover note. It later replaced that note with [the last version](build/handover.md). |
| Review 1 | [findings](logs/findings.md) | **Repair first.** Five findings. The builder had already doubted some of these points. |
| Rework 1 | [second version](check_links.py.v2), [rework-1.md](build/rework-1.md) | Four repaired, one left to the human. |
| Review 2 | [findings](logs/findings.md) | **Repair first.** One repair caused a new fault. The script still missed some links, in another form. |
| Human | [decision-3.md](build/decision-3.md) | The requirement was too wide, so the stand-in human narrowed it. Last round. |
| Rework 2 | [last version](check_links.py), [rework-2.md](build/rework-2.md), [handover.md](build/handover.md) | Simplified. |
| Review 3 | [findings](logs/findings.md) | **Repair first.** Five findings, none in the sample guides. |
| Human | [decision-4.md](build/decision-4.md) | Parked. |

## What it shows
- The builder tested its own work and reported that it worked. A fresh session still found faults, including one that a repair had caused.
- The same point came back each time in a new form. That was a sign that the requirement was wrong, not the code: "every link" has no end. In its list of conflicts, which is not included, the builder questioned the word before building, and the first answer did not narrow it enough.
- The rules stopped the loop. Without them, the reviewer could have softened its findings, or the rounds could have gone on.

## What it does not show
- The run does not show that the result is always better, or that this is the cheapest way to get a small script. For a job this size, one builder and one review may well be enough.
- The run contains no comparison. The builder built the script from the requirements and then improved it by trial and error, in two rework rounds. A reviewer in a fresh session tested it each time, but nobody built the same script without these agents to see which version was better. My wider system has separate evaluation agents for that kind of comparison. This run did not use them, and they are not in this repository.
- The run produced a script, not an agent.

## Run the script yourself
Run `python3 example/check_links.py` from the top folder of the repository. It reports three broken links in the sample guides. They are there on purpose.

## What differs from the skills in this repository
This run used a longer edition of the skills, and nobody has repeated the run with the short edition. The main differences:
- The reviewer now checks the advice of the analyst and the builder before the human sees it. In this run the human got the list and the conflicts without that review.
- The agents now keep [logs](../logs) of findings, tasks and lessons.
- The notes now move from `build/` to `archive/` when a task ends. This run ended before that rule, so its notes are still in `build/`.
