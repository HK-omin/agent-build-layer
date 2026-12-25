# Handover: broken-link check for the guides

> The builder's last handover note from [the example](../README.md), a real run. The note names `requirements.md`, which is not in this repository. The example page explains why.

State after rework round 2, the last one. For the cold-reviewer, in a fresh session. Yardstick: `requirements.md` as changed by `decision-1.md`, `decision-2.md` and `decision-3.md`, which narrows R1. Answers to review 2 are in `rework-2.md`; `rework-1.md` is history.

## What was built
`check_links.py` (140 lines), next to `docs/`. Run by hand: `python3 check_links.py`, or add another folder as argument. Owner: the maintainer of the guides.

| Requirement | Where in the script | Tested |
|---|---|---|
| R1 inline links and images on one line, outside code | `link_targets`, `check` | Today: the 3 known targets of 10. `opening.md` renamed, `coffee-machine.md` moved up: all affected links. |
| R2 nothing working reported | `lines_outside_code`, `TOKEN`, `file_path` | No false report today, nor on 71 made-up pages. |
| R3 guide and target named | `check`: `guide -> target` | Compared with the guides. |
| R4 changes nothing | files are only read | Checksums of `docs/` unchanged. |
| R5 standard library, offline | imports | Same result with the network cut off. |
| R6 clear outcome | `main`, codes 0, 1, 2 | All fixed: 0. Empty folder, wrong path, file as path, no links, non-UTF-8: 2. |
| Linked subfolders named, not followed | `find_guides`, `main` | Named with codes 0 and 2. |

Tested with Python 3.13 on Linux; today's guides also with 3.11 and 3.12. The test pages are gone.

## Replaced, merged or removed since v2
- Links and inline code over more than one line: removed, R1 no longer covers them.
- Following linked subfolders: replaced by naming them (decision 3).
- Two patterns for inline code and links: merged into one, `TOKEN`.
- The rule that a link around another link does not count: removed to save code. Both are now checked; the help text says so.
- The separate message for a folder without guides: merged into "no links to check in 0 guides".

`check_links.py.v1` and `.v2` are the previous versions.

## Left alone on purpose
- The three links broken today; the requester fixes those.
- Code samples in lists and quotes are still tracked. Without that, R2 fails on samples or links in nested lists are missed.

## Choices the request did not cover
1. An unreadable or non-UTF-8 guide stops the run with code 2 and is named.
2. A target starting with `/` is looked up from the top of the checked folder.
3. A link to an existing folder counts as working; `.markdown` files are read too.
4. Linked subfolders do not change the exit code: 0 means no broken links in what was checked.
5. If the checked folder is itself a link, its real place is used and shown.

## Doubts, check these hardest
1. **Inline code that runs over lines.** Lines are read one by one, so a link inside such code is reported, and a link beside it can be missed. The help text says so. Is a stated limit enough for R1 and R2 here?
2. **`lines_outside_code`** was shortened again and is still the most intricate part.
3. **Code 0 with linked subfolders:** someone who looks only at the code misses the notice.
4. **Size:** one line shorter than v1, no more. Most of what is left serves the code-sample rule.
5. **Not tested:** Windows, including its folder junctions, which may not be named; the requester's machine; wrong capitals, which are judged by the computer it runs on.

## Side effects
None on other files.
