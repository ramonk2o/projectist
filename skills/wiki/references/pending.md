# Pending items

A pending item is something the project still needs ("anota aí que eu preciso adicionar os exames depois"). The user's request is the yes: create it without asking again. An item the skill offered (in digestion or the check) is created only after the user's yes.

## Where it goes

The project has GitHub when `git remote -v` shows a github.com remote. Then create an issue with `gh issue create`, title and body in the wiki's language, and show its link. If `gh auth status` fails, tell the user and use `_issues/` instead.

Without GitHub, create `_issues/<n>-<slug>.md`, creating `_issues/` with the first item. `<n>` is one more than the highest number already there, open or closed, so numbers are never reused.

```markdown
---
title: Adicionar os exames de outubro
status: aberta
criada: 2026-11-28
---
<what is missing, in the user's words or the material's, and the reference it belongs to when one exists>
```

Keep the keys and the `status` values (`aberta`, `fechada`) as written, whatever the wiki's language.

Log each item created or closed in `_log.md`.

## Closing

When digestion brings what an open item was waiting for (read the open files in `_issues/`, or `gh issue list --state open`), close it and say so; when only part of it came, leave it open and say what's still missing. To close: on GitHub, `gh issue close` with a comment naming the reference; in `_issues/`, set `status: fechada` and add `fechada: <today>`. A closed file stays.

## Moving to GitHub

When a project with open items in `_issues/` gains a GitHub remote, offer once, in one line before the action you were asked for, to move them to issues, then go on with that action. Log the offer as `- <today>: _issues/ → GitHub: oferecido.`, exactly so, whatever the wiki's language, so it isn't repeated. On a yes, create one issue per open item, then close each file as above, adding a line with its issue's link.
