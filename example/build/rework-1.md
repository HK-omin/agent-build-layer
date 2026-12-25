# Rework 1: answers to review 1

Changed: `check_links.py` (183 lines, was 141). The reviewed version is kept as `check_links.py.v1`. `handover.md` is unchanged; where it differs from this note, this note is right.

| Finding | Answer | Where |
|---|---|---|
| 1. Indented code samples reported | **Repaired.** The script now tracks which list item or quote a line is in, and what came before it. All three cases are skipped; ordinary indented text in lists is still checked. | `without_code_blocks` (rewritten) |
| 2. Linked subfolders skipped | **Repaired.** They are read, each once, so a link that loops back does no harm. A link to a place inside the checked folder is not read twice. The help text says so. | `guide_files` (new) |
| 3. Some inline links missed | **Repaired.** Escaped quotes in a title and any depth of brackets in the link text now work. | `BRACKET` (replaces `LINK`), `link_targets` |
| 4. Zero links reads as all clear | **Repaired.** It now says "NOTHING WAS CHECKED: no links to check", code 2, as decided under Q2 for "nothing checked". The help text says so. | `main` |
| 5. No owner named | **Not changed.** It is not in the requirements, and naming an owner is the requester's decision. **Open for the human:** who updates the script when the guides start using another link form? | - |

## Tests
Python 3.13 on Linux, temporary copies, now removed.
- 37 small made-up pages on code samples, lists, quotes and link forms: 37 as expected; the reviewed version gets 19 right.
- Today's `docs/`: the same 3 broken of 10 links, also with Python 3.11 and 3.12; checksums identical before and after.
- `opening.md` renamed and `coffee-machine.md` moved up: the links to and from them are reported.
- All links fixed: code 0. Empty folder, wrong path, file as path, guides without links: code 2.
- Linked subfolder with a broken link, plus links looping back: reported once, no endless run.

## Also changed by these repairs
- An unclosed fenced code block in a list or quote now ends with that list or quote. Before, it hid every link after it.
- For a link inside another link's text, only the inner one counts, as in standard Markdown.

## Doubts, check these hardest
1. `without_code_blocks` is new and is the most intricate part. It follows the standard Markdown rules but is not a full parser.
2. `../` in a guide in a linked subfolder is looked up from where the link sits, not from where the real folder is.
3. Found while repairing: targets with parentheses inside parentheses, `a((b)).md`, are still missed. The help text now says so.
4. The script grew by 42 lines, while the requirements advise keeping it small.

Next step: the cold-reviewer, in a fresh session.
