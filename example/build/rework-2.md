# Rework 2: answers to review 2

Second and last round. Changed: `check_links.py`, now 140 lines (v1: 141, v2: 183). The reviewed version is kept as `check_links.py.v2`. Yardstick: `requirements.md` as changed by `decision-1.md`, `decision-2.md` and `decision-3.md`.

| Finding | Answer | Where |
|---|---|---|
| 1. Some inline links missed | **Two of the three forms are now a stated limit, one is repaired.** Links over more than one line are no longer covered (decision 3), and the help text says so. The stray-backtick form holds a link on one line, so it still counts; it is now reported, because each line is read on its own. | `link_targets`, `TOKEN` (replaces `BLOCK_END`, `CODE_SPAN`, `BRACKET`); help text |
| 2. Working `../` link in a linked subfolder reported | **Cause removed.** Linked subfolders are not followed (decision 3). Each is named: `NOT CHECKED, linked subfolder: ...`. If the checked folder is itself a link, its real place is used, so the same false report does not appear there. | `find_guides` (replaces `guide_files`), `main` |
| 3. "Each once" does not always hold | **Cause removed,** with finding 2. | `find_guides` |

From the checks and blind spots:
- **Owner:** the maintainer of the guides, named in the help text (decision 3).
- **`handover.md` out of date:** rewritten to the current state. It replaces `rework-1.md` where they differ.
- **HTML comments:** the help text now says that links in them are checked.
- **Wrong capitals:** not changed; still judged by the computer it runs on. Listed as a doubt in the handover, not in the help text.
- **Kept tests:** not added; the request names only the script. Open for the human.

## Tests
Python 3.13 on Linux, temporary copies, now removed.
- 71 made-up pages on code samples, lists, quotes, link forms and the stated limits: 71 as expected. The same pages on v1: 57, on v2: 67. I wrote pages and expected answers myself, for the narrowed R1.
- Review 1's code samples (list, heading, quote) and review 2's forms are among them.
- Today's `docs/`: the same 3 broken of 10 links, also with 3.11, 3.12 and the network cut off; checksums unchanged.
- `opening.md` renamed, `coffee-machine.md` moved up: 6 broken each, all affected links included.
- All links fixed: code 0, also with linked subfolders, which are named. Empty folder, only a linked subfolder, wrong path, file as path, no links, non-UTF-8 guide: code 2.

After these runs one last edit shortened `file_path` by a line. Today's guides and one page with website, encoded and heading links were run again after it. The 71 pages and the folder cases were not; the pages do not use that function.

Only the cold-reviewer can establish that no findings are left. If something is still open, decision 3 applies: the script is not used and the human decides.
