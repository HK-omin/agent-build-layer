#!/usr/bin/env python3
"""List the links in a folder of Markdown guides that point to a missing file.

Checked: inline links and images written on one line, [text](file.md) and
![text](image.png), in all .md and .markdown files, also in subfolders. A target
starting with "/" is looked up from the top of the folder. Code is skipped.
Not checked: every other form, such as links over more than one line, reference
links ([text][name]), HTML links, headings (#...), websites, and targets with a
plain space or parentheses inside parentheses. Linked subfolders are not
followed, but named as NOT CHECKED.
Can be judged wrongly: a line with inline code that runs on from or to another
line. Links in HTML comments, and links around another link, are checked too.

This script only reads. Owner: the maintainer of the guides. Exit code: 0 = no
broken links in what was checked, 1 = broken links, 2 = no links were checked.
"""
import argparse
import html
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

QUOTE = r" {0,3}> ?"
MARK = QUOTE + r"| {0,3}(?:[-*+]|\d{1,9}[.)])(?: {1,4}(?=[^ ])| |$)"
RULE = r" {0,3}([-*_])(?: *\1){2,} *$"
# A heading, a rule or the start of a fenced code block.
BLOCK = RULE + r"| {0,3}(?:#{1,6}(?: |$)|(?:=+|-+) *$|(?P<fence>`{3,}(?=[^`]*$)|~{3,}))"
# What matters on a line, from left to right: an escaped character, inline code,
# an opening bracket, or a closing one with its (target "title").
TOKEN = re.compile(
    r"""\\.|(`+)(?!`).+?(?<!`)\1(?!`)|`+|\[|\](?:
    \(\s*(?P<target><(?:\\.|[^<>\\])*>|(?!<)(?:\\.|[^\s()\\]|\((?:\\.|[^\s()\\])*\))*)
    (?:\s+(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\((?:\\.|[^()\\])*\)))?\s*\))?""",
    re.VERBOSE | re.ASCII,
)


def lines_outside_code(text):
    """Yield the lines outside code blocks, also in lists and quotes."""
    # inside: per open quote or list item, what a line in it must start with.
    inside, fence, in_paragraph = [], None, False
    for line in text.split("\n"):
        rest, depth = line.expandtabs(4), 0
        for start in inside:
            if not (match := re.match(start, rest)):
                break
            rest, depth = rest[match.end():], depth + 1
        if fence and depth == len(inside):
            fence = None if re.match(rf" {{0,3}}{fence}{fence[0]}* *$", rest) else fence
            continue
        while not re.match(RULE, rest) and (match := re.match(MARK, rest)):
            indent = rf" {{{max(match.end(), 2)}}}| *$"
            inside[depth:] = [QUOTE if ">" in match[0] else indent]
            rest, depth, in_paragraph = rest[match.end():], depth + 1, False
        block = re.match(BLOCK, rest)
        # A paragraph may run on without the indent or ">" of its list or quote.
        if block or not in_paragraph or not rest.strip():
            del inside[depth:]
        fence = block and block["fence"]
        is_code = rest.startswith("    ") and not in_paragraph
        in_paragraph = bool(rest.strip()) and not (is_code or block)
        if not (fence or is_code):
            yield line


def link_targets(text):
    """Yield the target of every inline link and image, as written."""
    for line in lines_outside_code(text):
        opened = 0
        for match in TOKEN.finditer(line):
            if opened and match["target"]:
                yield re.sub(r"^<(.*)>$", r"\1", match["target"])
            opened = max(opened + {"[": 1, "]": -1}.get(match[0][0], 0), 0)


def file_path(target):
    """Return the path part of a target, or "" if it names no file."""
    target = html.unescape(re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", target))
    website = re.match(r"[A-Za-z][A-Za-z0-9+.-]+:|//", target)
    return "" if website else unquote(re.split(r"[?#]", target)[0])


def find_guides(folder):
    """Return (guides, linked subfolders); the linked ones are not followed."""
    def stop(error):
        raise error

    guides, linked = [], []
    for parent, subfolders, names in os.walk(folder, onerror=stop):
        linked += [p for name in subfolders if (p := Path(parent, name)).is_symlink()]
        guides += [Path(parent, n) for n in names if re.search(r"(?i)\.(md|markdown)$", n)]
    return sorted(guides), sorted(linked)


def check(folder, guides):
    """Yield for every link to a file "" if it works, else the line to report."""
    for guide in guides:
        try:
            text = guide.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            raise OSError(f"{guide} is not UTF-8 text") from None
        for target in link_targets(text):
            if path := file_path(target):
                start = folder if path.startswith("/") else guide.parent
                works = os.path.exists(os.path.normpath(f"{start}/{path}"))
                name = guide.relative_to(folder).as_posix()
                yield "" if works else f"{name} -> {target}"


def main():
    layout = argparse.RawDescriptionHelpFormatter
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=layout)
    docs = Path(__file__).resolve().parent / "docs"
    parser.add_argument("folder", nargs="?", type=Path, default=docs, help="default: docs/")
    folder = parser.parse_args().folder.resolve()
    # A character the terminal cannot show must not crash the report.
    sys.stdout.reconfigure(errors="backslashreplace")

    try:
        guides, linked = find_guides(folder)
        for path in linked:
            print(f"NOT CHECKED, linked subfolder: {path.relative_to(folder).as_posix()}")
        found = list(check(folder, guides))
        if not found:
            raise OSError(f"no links to check in {len(guides)} guides in {folder}")
    except OSError as error:
        print(f"NOTHING WAS CHECKED: {error}", file=sys.stderr)
        return 2

    broken = [line for line in found if line]
    result = f"{len(broken)} BROKEN" if broken else "No broken links"
    result += f": {len(found)} links checked in {len(guides)} guides in {folder}"
    print(*broken, result, sep="\n")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
