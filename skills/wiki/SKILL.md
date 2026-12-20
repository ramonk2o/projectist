---
name: wiki
description: "Keeps a project's wiki of short references indexed in CLAUDE.md: creates it, saves, digests _in/, researches, notes and lists pending items, checks it, reads a sibling's wiki. E.g. 'salva isso', 'digere os arquivos', 'anota que falta o exame', 'o que tá pendente?', 'considera o wiki de Saude'."
---

# Wiki

Keeps a project's context in short reference files, one per subject, indexed in a block of the project's CLAUDE.md, so Claude reads each one only when a conversation needs it.

## The wiki

```
CLAUDE.md     the block: language, format, opening, core, index, fixed instruction
_in/          files waiting to be digested
_tmp/         working files: research, prototypes, downloads, drafts
_src/         digested originals and notes, dated; never edited
_ref/         references, one per subject, and _log.md, one line per event
_issues/      pending items, only in a project without GitHub
```

## Before any action

1. Read the project's CLAUDE.md. If it has no block between `<!-- projectist:inicio -->` and `<!-- projectist:fim -->`, create the wiki first (`references/create.md`), then go on with the action asked once the user answers; a consult of a sibling (`references/consult.md`) needs no wiki here: without one, skip the steps below and talk in the user's language.
2. Read the block. Its language line gives the wiki's language: write every file and talk to the user in it, even when a source arrives in another language.
3. Read the references the action will touch.
4. Unless the user only asks to see the pending items, if `_issues/` has open items, `git remote -v` shows GitHub and the log has no `_issues/ → GitHub` line, offer to move them (`references/pending.md`, Moving to GitHub).

## Actions

| The user asks to... | Read |
|---|---|
| create the wiki | `references/create.md` |
| save something said in the conversation ("salva isso") | `references/save.md` |
| digest the files in `_in/` ("digere os arquivos") | `references/digest.md` |
| keep a document pasted in the conversation or given as a link (an e-mail, a report) | `references/digest.md`, A pasted or linked document |
| check the whole wiki ("checa o wiki") | `references/check.md` |
| update the wiki to the current format ("atualiza o wiki", with no new content to bring in) | `references/update.md` |
| note a pending item ("anota aí que falta o exame") | `references/pending.md` |
| see the open pending items ("o que tá pendente?") | `references/pending.md`, Listing |
| research something for the project ("pesquisa…") | `references/research.md` |
| consult a sibling project's wiki ("considera o que está no wiki de Saude"), or close this wiki to that | `references/consult.md` |

## Rules for every action

- **Write only inside the block** in CLAUDE.md, and in the parent folder's CLAUDE.md only inside the map of sibling projects (`references/map.md`). Never change a line outside them.
- **`_src/` only receives files.** Never edit or delete one there.
- **`.gitkeep`:** `_in/`, `_tmp/`, `_src/` and `_ref/` each keep an empty `.gitkeep`, so Git tracks them while empty. Never move or delete it, and never count it as a file of the folder. When a flow needs one of these folders and it's missing, create it with its `.gitkeep`.
- **Conflicts:** when something new contradicts a reference, show both versions with their sources and ask which holds, unless the user already said the old one changed. Never overwrite in silence. A statement that only narrows another, a case the other didn't cover ("nas férias, aulas só de manhã" beside "aulas às terças"), doesn't contradict it: keep the old one and write the new case beside it, in the reference that holds the old one.
- **Traceable:** every statement in a reference comes from a file listed in its `sources`. Nothing from memory or general knowledge.
- **Core:** propose an item only when forgetting it would cause a serious error (a restriction, an allergy, a decision that can't be contradicted) and a reference already states it, so an item that leaves the core stays in the wiki. At most 10 items: when proposals would pass that, propose which items leave, new or already in the core, keeping health or legal restrictions first, then decisions, then the rest. An item enters or leaves only on the user's yes, except an expired one (Expired lines); log it.
- **Log:** `_ref/_log.md`, which is not a reference: never index it. A wiki that still has `_log.md` at the root keeps writing there until the update moves it, so there is only one log.
- **Expired lines:** when an action reads a reference or the core, it first removes each line, or core item, whose `until` date (Formats) is before today, so an expired line is never a conflict. The check and the update don't remove them on reading: the check proposes their removal and applies it only on the user's yes, and the update changes only the format. Keep the note in `sources`, set the reference's `updated` to today, drop from its index row the words no remaining statement supports, log all of one action's removals in one line of `_ref/_log.md`, naming each reference (a deleted one by a link to it, then a link to each file in its `sources`, each link followed by the `(expired)` mark, so the check reports neither the deleted reference's links in the log as broken nor its files as uncited), and report them in one line. A reference left with no statements is deleted, with its index row and the "See also" links to it; while a core item links to it after expired core items are removed, keep it and say so in the report. Outside the check, no yes is needed: the note in `_src/` and the log keep the history.
- **Size:** a reference has at most 120 lines. When an addition would pass that, split it into two subjects and update the index.

## Formats

Write every fixed name in English, whatever the wiki's language: a reference's `updated` and `sources` keys and its "See also" line, the file prefixes, keys and values the flows give, the `until` and `(expired)` marks, and the `_issues/ → GitHub: offered.` log line. Titles and content follow the wiki's language.

**Reference** (`_ref/<subject>.md`, a short lowercase slug):

```markdown
---
updated: 2026-11-27
sources: [_src/2026-11-20_exame-sangue.pdf, _src/2026-11-27_conversation-vitamina-d.md]
---
# Vitamina D

- Último valor: 22 ng/mL (20/11/2026), abaixo do ideal.

See also: [Exames](exames.md)
```

A value that a source or the user refers to without giving gets a mark in the wiki's language, with where it might be (what the source or the user said about it), never a guess; a value the user says they don't know or remember counts:

```markdown
- Colesterol HDL: (faltando: citado no laudo de outubro, que não veio)
```

The mark's word follows the wiki's language (`missing` in English), so it is not a fixed name. In a table it goes in the value's cell. When the value arrives, it replaces the mark.

A statement, or a core item, that holds only until a date ends with the `until` mark, dated the last day of the period stated, never rounded up. It is expired when its date is before today:

```markdown
- Viagem a Itupeva na primeira semana de janeiro de 2027. (until 2027-01-07)
```

One reference per subject, never per source. When the difference matters, separate facts, decisions (with the why) and preferences under their own headings: they age differently. "See also" uses plain Markdown links to neighboring references, never `[[wikilinks]]`.

**Index row** (in the block's table): when to read the reference, as the words a conversation would use, not a summary of it.

```markdown
| comida, receitas, lanches, dieta | [alimentacao.md](_ref/alimentacao.md) |
```

**Core item** (in the block's core): the rule in one line, ending with a link to the reference that states it, titled as that reference, then the `until` mark when the rule holds only until a date.

```markdown
- Intolerância à lactose: nunca sugerir laticínios sem uma alternativa sem lactose ([Alimentação](_ref/alimentacao.md))
```

**Log line** (`_ref/_log.md`, newest last; links relative to `_ref/`):

```markdown
- 2026-11-20: exame de sangue digerido em [Exames](exames.md) e [Vitamina D](vitamina-d.md).
- 2027-01-08: linhas vencidas removidas de [Agenda](agenda.md); [Viagem a Itupeva](viagem-itupeva.md) (expired) excluída, nota [2026-12-09-itupeva.md](../_src/2026-12-09-itupeva.md) (expired).
```

## Before reporting

Reread what you wrote against the rules above: every new statement traces to a listed source, each touched reference is in the index with a trigger row, nothing outside the block, or the parent's map, changed, and the log has the event. Fix what fails, then report.
