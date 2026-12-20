#!/usr/bin/env python3
"""Mechanical check of a projectist wiki. Reports; changes nothing.

Usage: check_wiki.py <project-dir> [reference ...]
Files in _ref/ starting with _ (the log, _ref/_log.md) are not references.
With references (paths relative to the project, e.g. _ref/exames.md), only
those get the size, link, sources, expired-line and "See also" checks (a link
back is checked in both directions of a pair with one of them); the format,
index, core, folder, _in/ and _src/ checks always run. A line of a reference,
or a core item, ending in (until YYYY-MM-DD) with a date before today is
reported as expired, with its file and line number. A reference's sources are
paths relative to the project; a file in _src/ that no reference lists in its
sources is reported, unless the log links it followed by (expired): a source of
a reference deleted when all its lines expired. A broken link in the log is
reported, unless the log links its target followed by (expired) somewhere: such
a reference was deleted on purpose. The current format is the last
"## Format N" heading of references/format-changes.md; a block without a
format line is format 0.
From format 3, each core item links to a reference in _ref/.
Without references, the map in the parent folder's CLAUDE.md (between its own
markers) is checked too: each sibling folder whose wiki is open needs a row,
and each row's folder needs an open wiki.
Exit code: 0 when nothing is found, 1 when something is, 2 on bad usage.
"""
import os
import re
import sys
from datetime import date

START, END = "<!-- projectist:inicio -->", "<!-- projectist:fim -->"
MAP_START, MAP_END = "<!-- projectist:map-start -->", "<!-- projectist:map-end -->"
CLOSED = "<!-- projectist:consult closed -->"
MAP_ROW = re.compile(r"^\|.*\|\s*`([^`/]+)/?`\s*\|\s*$")
MAX_REF_LINES, MAX_CORE = 120, 10
CORE_LINKS = 3  # the format from which each core item links to its reference
FOLDERS = ("_in", "_tmp", "_src", "_ref")
IGNORED = {".DS_Store", "Thumbs.db", ".gitkeep"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
EXPIRED_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)\s*\(expired\)")
STAMP = re.compile(r"<!-- projectist:format (\d+) -->")
UNTIL = re.compile(r"\(until (\d{4}-\d{2}-\d{2})\)\s*$")
CHANGES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "format-changes.md")


def current_format():
    formats = re.findall(r"^## Format (\d+)\s*$", open(CHANGES, encoding="utf-8").read(), re.M)
    return int(formats[-1]) if formats else 0


def expired(line):
    """Whether a line ends in an `until` mark dated before today."""
    match = UNTIL.search(line)
    try:
        return bool(match) and date.fromisoformat(match.group(1)) < date.today()
    except ValueError:
        return False


def links(text):
    for target in LINK.findall(text):
        if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
            continue
        yield target.split("#")[0]


def sources(text):
    """The paths listed in a reference's front matter `sources`, inline or as a list."""
    match = re.match(r"---\n(.*?)\n---", text, re.S)
    if not match:
        return []
    found, in_list = [], False
    for line in match.group(1).splitlines():
        key = re.match(r"sources:\s*(.*)$", line)
        if key:
            value = key.group(1).strip()
            in_list = not value
            found += [v.strip().strip("'\"") for v in value.strip("[]").split(",") if v.strip()]
        elif in_list and line.strip().startswith("- "):
            found.append(line.strip()[2:].strip().strip("'\""))
        else:
            in_list = False
    return found


def see_also(text):
    """The references a reference's "See also" line links to, as paths relative to the project."""
    targets = set()
    for line in text.splitlines():
        if line.strip().startswith("See also"):
            targets |= {os.path.normpath(os.path.join("_ref", t)) for t in links(line)}
    return targets


def wiki_state(folder):
    """None when the folder has no wiki, else "open" or "closed"."""
    claude = os.path.join(folder, "CLAUDE.md")
    text = open(claude, encoding="utf-8").read() if os.path.isfile(claude) else ""
    if START not in text or END not in text:
        return None
    return "closed" if CLOSED in text.split(START, 1)[1].split(END, 1)[0] else "open"


def check_map(root):
    """What is wrong with the map of sibling projects in the parent folder's CLAUDE.md."""
    parent = os.path.dirname(os.path.abspath(root))
    claude = os.path.join(parent, "CLAUDE.md")
    text = open(claude, encoding="utf-8").read() if os.path.isfile(claude) else ""
    found, rows = [], []
    has_map = MAP_START in text and MAP_END in text
    if has_map:
        for line in text.split(MAP_START, 1)[1].split(MAP_END, 1)[0].splitlines():
            match = MAP_ROW.match(line.strip())
            if match:
                rows.append(match.group(1))
    for name in rows:
        state = wiki_state(os.path.join(parent, name))
        if state is None:
            found.append(f"../CLAUDE.md: map row points to {name}/, which has no wiki")
        elif state == "closed":
            found.append(f"../CLAUDE.md: map row points to {name}/, whose wiki is closed")
    for name in sorted(os.listdir(parent)):
        if os.path.isdir(os.path.join(parent, name)) and name not in rows and wiki_state(os.path.join(parent, name)) == "open":
            found.append(f"../CLAUDE.md: map has no row for {name}/")
    if found and not has_map:
        found.insert(0, "../CLAUDE.md: no map of sibling projects")
    return found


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
    heading = 0
    for number, line in enumerate(block.splitlines(), text[:text.index(START)].count("\n") + 1):
        if line.startswith("## "):
            heading += 1
        elif heading == 1 and line.strip().startswith("- ") and expired(line):
            found.append(f"CLAUDE.md:{number}: expired core item: {line.strip()}")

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
    texts = {ref: open(os.path.join(root, ref), encoding="utf-8").read() for ref in refs}
    neighbors = {ref: see_also(texts[ref]) for ref in refs}
    for ref in refs:
        if only and ref not in only:
            continue
        lines = texts[ref].splitlines()
        if len(lines) > MAX_REF_LINES:
            found.append(f"{ref}: {len(lines)} lines, over {MAX_REF_LINES}")
        for number, line in enumerate(lines, 1):
            if expired(line):
                found.append(f"{ref}:{number}: expired: {line.strip()}")
        for target in links(texts[ref]):
            if not os.path.exists(os.path.normpath(os.path.join(root, "_ref", target))):
                found.append(f"{ref}: broken link to {target}")
        for source in sources(texts[ref]):
            if not os.path.exists(os.path.join(root, os.path.normpath(source))):
                found.append(f"{ref}: source {source} doesn't exist")
    for ref in refs:
        for other in sorted(neighbors[ref] & set(refs)):
            if ref not in neighbors[other] and (not only or ref in only or other in only):
                found.append(f"{ref}: \"See also\" links to {os.path.basename(other)}, which doesn't link back")

    logs = [(log, base, open(os.path.join(root, log), encoding="utf-8").read())
            for log, base in (("_ref/_log.md", "_ref"), ("_log.md", ""))
            if os.path.isfile(os.path.join(root, log))]
    kept = {os.path.normpath(os.path.join(base, t)) for _, base, text in logs for t in EXPIRED_LINK.findall(text)}
    for log, base, text in logs:
        for target in links(text):
            path = os.path.normpath(os.path.join(base, target))
            if path not in kept and not os.path.exists(os.path.join(root, path)):
                found.append(f"{log}: broken link to {target}")

    for d in FOLDERS:
        if not os.path.isdir(os.path.join(root, d)):
            found.append(f"{d}/: missing")
        elif not os.path.isfile(os.path.join(root, d, ".gitkeep")):
            found.append(f"{d}/.gitkeep: missing")

    cited = {os.path.normpath(s) for ref in refs for s in sources(texts[ref])} | kept
    src_dir = os.path.join(root, "_src")
    if os.path.isdir(src_dir):
        for name in sorted(os.listdir(src_dir)):
            path = os.path.join("_src", name)
            if name not in IGNORED and not any(c == path or c.startswith(path + os.sep) for c in cited):
                found.append(f"{path}: no reference cites it in sources")

    in_dir = os.path.join(root, "_in")
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if name not in IGNORED:
                found.append(f"_in/{name}: not digested")

    if not only:
        found += check_map(root)

    for line in found:
        print(line)
    if not found:
        print("wiki ok")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
