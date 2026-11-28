#!/usr/bin/env python3
"""Run the plugin on a copy of a test wiki, outside ~/Projects and /private/tmp.

The wikis live in tests/wikis/. Each run copies one to ~/.projectist-tests/<wiki>,
where Claude loads its CLAUDE.md (it doesn't under /private/tmp, and a copy inside
this repository would also load the repository's own CLAUDE.md).

  python3 tests/sandbox.py prepare <wiki> [--in FILE ...]
      copy the wiki (and files into its _in/) and print its path
  python3 tests/sandbox.py run <wiki> "<request>" [--in FILE ...] [--keep]
      prepare, run `claude -p` with this checkout as the plugin, print the tool
      calls, the answer and what changed; delete the copy unless --keep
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
TOOLS = (
    "Read,Write,Edit,Glob,Grep,Skill,Agent,WebSearch,WebFetch,"
    "Bash(ls *),Bash(mkdir *),Bash(mv *),Bash(date*),Bash(python3 *),Bash(git remote*)"
)


def prepare(wiki, inbox):
    src = os.path.join(WIKIS, wiki)
    if not os.path.isdir(src):
        sys.exit(f"no test wiki '{wiki}'; there are: {', '.join(sorted(os.listdir(WIKIS)))}")
    dest = os.path.join(BASE, wiki)
    shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree(src, dest)
    for d in ("_in", "_src", "_ref"):  # git keeps no empty folders
        os.makedirs(os.path.join(dest, d), exist_ok=True)
    for f in inbox:
        shutil.copy(f, os.path.join(dest, "_in"))
    return dest


def run(wiki, request, inbox, keep):
    dest = prepare(wiki, inbox)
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
    print("\nCHANGED", flush=True)
    subprocess.run(["git", "diff", "--no-index", "--stat", os.path.join(WIKIS, wiki), dest])
    if keep:
        print(f"\nkept: {dest}")
    else:
        shutil.rmtree(dest)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("prepare")
    a.add_argument("wiki")
    a.add_argument("--in", dest="inbox", nargs="*", default=[])
    b = sub.add_parser("run")
    b.add_argument("wiki")
    b.add_argument("request")
    b.add_argument("--in", dest="inbox", nargs="*", default=[])
    b.add_argument("--keep", action="store_true")
    sub.add_parser("clean")
    args = p.parse_args()
    if args.cmd == "prepare":
        print(prepare(args.wiki, args.inbox))
    elif args.cmd == "run":
        run(args.wiki, args.request, args.inbox, args.keep)
    else:
        shutil.rmtree(BASE, ignore_errors=True)


if __name__ == "__main__":
    main()
