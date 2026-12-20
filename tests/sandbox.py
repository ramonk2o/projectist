#!/usr/bin/env python3
"""Run the plugin on a copy of a test wiki, outside ~/Projects and /private/tmp.

The wikis live in tests/wikis/. Each run copies one to ~/.projectist-tests/<wiki>,
where Claude loads its CLAUDE.md (it doesn't under /private/tmp, and a copy inside
this repository would also load the repository's own CLAUDE.md).

  python3 tests/sandbox.py prepare <wiki> [--in FILE ...] [--sibling WIKI ...] [--parent FILE]
      copy the wiki (and files into its _in/), and each sibling wiki beside it
      under the same parent, with FILE as the parent's CLAUDE.md (a map of
      sibling projects, e.g. tests/parents/map.md), and print its path
  python3 tests/sandbox.py run <wiki> "<request>" [--in FILE ...] [--sibling WIKI ...] [--parent FILE] [--keep]
      prepare, run `claude -p` in the wiki with this checkout as the plugin, print
      the tool calls, the answer and what changed in each copy; delete the copies
      unless --keep
  python3 tests/sandbox.py clean
      delete ~/.projectist-tests
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKIS = os.path.join(REPO, "tests", "wikis")
BASE = os.path.expanduser("~/.projectist-tests")
PARENT = os.path.join(BASE, "CLAUDE.md")
TOOLS = (
    "Read,Write,Edit,Glob,Grep,Skill,Agent,WebSearch,WebFetch,"
    "Bash(ls *),Bash(mkdir *),Bash(mv *),Bash(cp *),Bash(date*),Bash(shasum *),Bash(python3 *),Bash(git remote*)"
)


def copy(wiki):
    src = os.path.join(WIKIS, wiki)
    if not os.path.isdir(src):
        sys.exit(f"no test wiki '{wiki}'; there are: {', '.join(sorted(os.listdir(WIKIS)))}")
    dest = os.path.join(BASE, wiki)
    shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree(src, dest)
    return dest


def prepare(wiki, inbox, siblings=(), parent=None):
    if wiki in siblings:
        sys.exit(f"'{wiki}' can't be its own sibling")
    dest = copy(wiki)
    if os.path.exists(PARENT):
        os.remove(PARENT)
    if parent:
        shutil.copy(parent, PARENT)
    for f in inbox:
        shutil.copy(f, os.path.join(dest, "_in"))
    for sibling in siblings:
        copy(sibling)
    return dest


def run(wiki, request, inbox, siblings, parent, keep):
    dest = prepare(wiki, inbox, siblings, parent)
    cmd = [
        "claude", "-p", request, "--plugin-dir", REPO,
        "--permission-mode", "acceptEdits", "--allowedTools", TOOLS,
        "--output-format", "stream-json", "--verbose",
    ]
    proc = subprocess.Popen(cmd, cwd=dest, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    for line in proc.stdout:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "assistant" and not event.get("parent_tool_use_id"):
            for c in event["message"]["content"]:
                if c.get("type") == "tool_use":
                    print("TOOL", c["name"], json.dumps(c["input"], ensure_ascii=False)[:200])
        elif event.get("type") == "result":
            print("\nANSWER\n" + event.get("result", ""))
    proc.wait()
    for name in [wiki, *siblings]:
        print(f"\nCHANGED in {name}", flush=True)
        subprocess.run(["git", "diff", "--no-index", "--stat", os.path.join(WIKIS, name), os.path.join(BASE, name)])
    if parent:
        print("\nCHANGED in the parent's CLAUDE.md", flush=True)
        subprocess.run(["git", "diff", "--no-index", parent, PARENT])
    if keep:
        print(f"\nkept: {dest}")
    else:
        for name in [wiki, *siblings]:
            shutil.rmtree(os.path.join(BASE, name))
        if os.path.exists(PARENT):
            os.remove(PARENT)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("prepare")
    a.add_argument("wiki")
    a.add_argument("--in", dest="inbox", nargs="*", default=[])
    a.add_argument("--sibling", dest="siblings", nargs="*", default=[])
    a.add_argument("--parent")
    b = sub.add_parser("run")
    b.add_argument("wiki")
    b.add_argument("request")
    b.add_argument("--in", dest="inbox", nargs="*", default=[])
    b.add_argument("--sibling", dest="siblings", nargs="*", default=[])
    b.add_argument("--parent")
    b.add_argument("--keep", action="store_true")
    sub.add_parser("clean")
    args = p.parse_args()
    if args.cmd == "prepare":
        print(prepare(args.wiki, args.inbox, args.siblings, args.parent))
    elif args.cmd == "run":
        run(args.wiki, args.request, args.inbox, args.siblings, args.parent, args.keep)
    else:
        shutil.rmtree(BASE, ignore_errors=True)


if __name__ == "__main__":
    main()
