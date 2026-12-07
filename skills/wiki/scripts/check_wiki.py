#!/usr/bin/env python3
"""Mechanical check of a projectist wiki. Reports; changes nothing.

Usage: check_wiki.py <project-dir> [reference ...]
Files in _ref/ starting with _ (the log, _ref/_log.md) are not references.
With references (paths relative to the project, e.g. _ref/exames.md), only
those get the size and link checks; the format, index, core, folder and _in/
checks always run. The current format is the last "## Format N" heading of
references/format-changes.md; a block without a format line is format 0.
From format 3, each core item links to a reference in _ref/.
Exit code: 0 when nothing is found, 1 when something is, 2 on bad usage.
"""
import os
import re
import sys

START, END = "<!-- projectist:inicio -->", "<!-- projectist:fim -->"
MAX_REF_LINES, MAX_CORE = 120, 10
CORE_LINKS = 3  # the format from which each core item links to its reference
FOLDERS = ("_in", "_tmp", "_src", "_ref")
IGNORED = {".DS_Store", "Thumbs.db", ".gitkeep"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
STAMP = re.compile(r"<!-- projectist:format (\d+) -->")
CHANGES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "format-changes.md")


def current_format():
    formats = re.findall(r"^## Format (\d+)\s*$", open(CHANGES, encoding="utf-8").read(), re.M)
    return int(formats[-1]) if formats else 0


def links(text):
    for target in LINK.findall(text):
        if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
            continue
        yield target.split("#")[0]


def main(argv):
    if len(argv) < 2 or not os.path.isdir(argv[1]):
        print(__doc__.strip())
        return 2
    root = argv[1]
    only = [os.path.normpath(p) for p in argv[2:]]
    found = []

    claude = os.path.join(root, "CLAUDE.md")
    text = open(claude, encoding="utf-8").read() if os.path.isfile(claude) else ""
    if START not in text or END not in text:
        print("CLAUDE.md: no projectist block")
        return 1
    block = text.split(START, 1)[1].split(END, 1)[0]

    stamp, current = STAMP.search(block), current_format()
    wiki_format = int(stamp.group(1)) if stamp else 0
    if wiki_format < current:
        found.append(f"CLAUDE.md: format {wiki_format}{'' if stamp else ' (no stamp)'}, behind the current format {current}")
    elif wiki_format > current:
        found.append(f"CLAUDE.md: format {wiki_format}, newer than this plugin's {current}")

    sections = re.split(r"^## .*$", block, flags=re.M)
    core = sections[1] if len(sections) > 1 else ""
    core_items = [l for l in core.splitlines() if l.strip().startswith("- ")]
    if len(core_items) > MAX_CORE:
        found.append(f"CLAUDE.md: core has {len(core_items)} items, over {MAX_CORE}")
    if wiki_format >= CORE_LINKS:
        for item in core_items:
            if not any(os.path.normpath(t).startswith("_ref" + os.sep) for t in links(item)):
                found.append(f"CLAUDE.md: core item with no link to _ref/: {item.strip()}")

    indexed = set()
    for line in block.splitlines():
        if not line.strip().startswith("|"):
            continue
        for target in links(line):
            path = os.path.normpath(target)
            indexed.add(path)
            if not os.path.isfile(os.path.join(root, path)):
                found.append(f"CLAUDE.md: index points to {target}, which doesn't exist")
    for target in links(block):
        path = os.path.normpath(target)
        if path not in indexed and not os.path.exists(os.path.join(root, path)):
            found.append(f"CLAUDE.md: broken link to {target}")

    ref_dir = os.path.join(root, "_ref")
    refs = sorted(
        os.path.join("_ref", f) for f in (os.listdir(ref_dir) if os.path.isdir(ref_dir) else [])
        if f.endswith(".md") and not f.startswith("_")
    )
    for ref in refs:
        if ref not in indexed:
            found.append(f"{ref}: not in the index")
    for ref in refs:
        if only and ref not in only:
            continue
        lines = open(os.path.join(root, ref), encoding="utf-8").read().splitlines()
        if len(lines) > MAX_REF_LINES:
            found.append(f"{ref}: {len(lines)} lines, over {MAX_REF_LINES}")
        for target in links("\n".join(lines)):
            if not os.path.exists(os.path.normpath(os.path.join(root, "_ref", target))):
                found.append(f"{ref}: broken link to {target}")

    for log, base in (("_ref/_log.md", "_ref"), ("_log.md", "")):
        path = os.path.join(root, log)
        if not os.path.isfile(path):
            continue
        for target in links(open(path, encoding="utf-8").read()):
            if not os.path.exists(os.path.normpath(os.path.join(root, base, target))):
                found.append(f"{log}: broken link to {target}")

    for d in FOLDERS:
        if not os.path.isdir(os.path.join(root, d)):
            found.append(f"{d}/: missing")
        elif not os.path.isfile(os.path.join(root, d, ".gitkeep")):
            found.append(f"{d}/.gitkeep: missing")

    in_dir = os.path.join(root, "_in")
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if name not in IGNORED:
                found.append(f"_in/{name}: not digested")

    for line in found:
        print(line)
    if not found:
        print("wiki ok")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
