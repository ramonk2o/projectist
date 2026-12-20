# Pending items

A pending item is something the project still needs ("anota aí que eu preciso adicionar os exames depois"). The user's request is the yes: create it without asking again. An item the skill offered (in digestion, a save or the check) is created only after the user's yes.

## One item per missing thing

Digestion, a save and the check offer one pending item per missing thing, leaving out what an open item already covers. A cited document and the marks whose values it would bring are one item, titled with the document, its text saying where the document was cited and which marks it fills. A mark with no such document, and a cited document that fills no mark, are items of their own. So are an unsure statement a digest left out, its text the statement, its source and the question that confirms it, and a conflict waiting for an answer, its text both versions with their sources. When the user answers before saying yes to the item, it isn't created: the conflict's answer is written as digest does (`digest.md`, step 4), and a confirmation is saved (`save.md`).

## Where it goes

The project has GitHub when `git remote -v` shows a github.com remote. Then create an issue with `gh issue create`, title and body in the wiki's language, and show its link. If `gh auth status` fails, tell the user and use `_issues/` instead.

Without GitHub, create `_issues/<n>-<slug>.md`, creating `_issues/` with the first item. `<n>` is one more than the highest number already there, open or closed, so numbers are never reused.

```markdown
---
title: Adicionar os exames de outubro
status: open
created: 2026-11-28
---
<what is missing, in the user's words or the material's, and the reference it belongs to when one exists>
```

Log each item created or closed in `_ref/_log.md`.

## Closing

When digestion or a save brings what an open item was waiting for (read the open files in `_issues/`, or `gh issue list --state open`), close it and say so; when only part of it came, leave it open and say what's still missing. Where the reference carries the mark of a value that came, the value replaces it (digest and save do it). To close: on GitHub, `gh issue close` with a comment naming the reference; in `_issues/`, set `status: closed` and add `closed: <today>`. A closed file stays.

## Listing

When the user asks what's pending ("o que tá pendente?"), list the open items in the conversation, in one list oldest first whichever place they are in, one line each: its title, the day it was created and its link (an issue) or its path (a file in `_issues/`). Read the open files in `_issues/` and, when the project has GitHub, `gh issue list --state open --limit 500`; if `gh auth status` fails, say so and list what `_issues/` holds. With no open item, say so in one line. Write nothing, not even a log line, and close nothing.

## Moving to GitHub

When a project with open items in `_issues/` gains a GitHub remote, offer once, in one line before the action you were asked for, to move them to issues, then go on with that action. Log the offer as `- <today>: _issues/ → GitHub: offered.`, exactly so, so it isn't repeated; look for that line in the log wherever it is, `_ref/_log.md` or, in an older wiki, `_log.md` at the root. On a yes, create one issue per open item, then close each file as above, adding a line with its issue's link.
