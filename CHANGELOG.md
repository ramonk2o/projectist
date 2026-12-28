# Changelog

All notable changes to this plugin are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html),
applied to how the skills behave.

## [Unreleased]

## [0.7.0] - 2026-12-28

Claude can interview you: a new skill asks what a goal needs in short rounds and keeps your answers in the wiki.

### Added

- interview: a new skill that interviews you on a topic, for a goal ("me entrevista sobre viagens"). It reads the wiki first, shows a short list of what it needs to know, asks in rounds of 3 or 4 questions that build on your answers, and saves each round in the wiki. Before saving impressions about people, it warns that others may read the folder and asks whether they go in. Without a wiki, it offers to create one, or ends with a summary in the conversation. It starts only when you ask.

## [0.6.0] - 2026-12-21

Wikis talk to their siblings: a project can consult a sibling project's wiki, and a map in the parent folder finds it by subject; pasted documents are digested whole, and pending items can be listed.

### Added

- wiki: a document pasted in the conversation or given as a link (an e-mail, a report, someone's message) is written whole to `_in/` and digested alone, so its original stays in `_src/`, instead of being saved as a conversation note; the user's own words are still saved, and in doubt it is taken as a document and the report says so. A link is opened only with a tool that returns the document whole (Google Drive, Claude Docs); otherwise nothing is written and the wiki asks for the file or the pasted text. Other files waiting in `_in/` stay there and are named in the report, after research too.
- wiki: "o que tá pendente?" lists the open pending items in the conversation, oldest first, from `_issues/` and the project's open GitHub issues, each with its date and link or path; nothing is written or closed.
- wiki: "considera o que está no wiki de Saude" consults a sibling project's wiki, a folder with a wiki under the same parent, found by its name: it reads only the references that matter for the request, applies the sibling's core items that touch it, names the project and reference after each fact, and never writes there; a fact is kept here only through "salva isso", with its origin. A new wiki's block has a consult line, `open`, that the user can have set to `closed` to keep siblings out; a block without it is open, so the format doesn't change.
- wiki: creating a wiki adds its row, its subject and folder, to a map of sibling projects in the parent folder's CLAUDE.md, between markers of its own, asking first when that file has no map yet. Claude Code loads that file in every project under it, so "o que eu sei sobre minha saúde?" finds the sibling by subject, and a request that only touches a sibling's subject gets an offer to consult it. A closed wiki leaves the map, and the check reports a sibling wiki missing from it and a row whose folder has no open wiki.
- think: in a conversation, "considera o que está no wiki de Saude" brings a sibling project's context in through the wiki's consult, without writing there, then goes back to the conversation. When only the map of sibling projects points to a sibling whose subject the conversation touches, think first asks in one sentence naming that project, and consults only on a yes.

### Changed

- wiki: a digest no longer writes what a document doesn't state for sure ("a confirmar", "talvez") as a statement: it offers it as a pending item with the question that confirms it, and offers each contradiction still waiting for an answer the same way, so neither is lost when the conversation ends. A date the document gives relative to itself ("até o fim do ano") is counted from the document's own date, not today.
- wiki: before writing, save and digest search every reference for the key words of what they write, not only the subject's reference, so a contradiction stated elsewhere is shown as a conflict. A statement that only narrows another, a case it didn't cover ("nas férias, aulas só de manhã" beside "aulas às terças"), isn't a conflict: the old one stays, with the new case beside it; the check no longer reports it as a contradiction.
- wiki: "atualiza o wiki" starts the `update-judge` only when a format change it applied moves content (formats 2 and 3), saving its time and tokens when the update only replaces the block's last paragraph or adds `_tmp/`; the report says when the judge didn't run.

### Fixed

- wiki: a digested original whose name already exists in `_src/` (two different `exame.pdf` on the same day) gets `-2`, `-3` before its extension, as a saved note does, instead of overwriting the earlier original.

## [0.5.0] - 2026-12-09

Lines can hold only until a date: the wiki writes an `(until YYYY-MM-DD)` end, conversations ignore what expired, the wiki's actions remove it, and the check lists what's past due.

### Added

- wiki: a statement or core item that holds only until a date ends with `(until YYYY-MM-DD)`, the last day of the period stated, never rounded up (`- Viagem a Itupeva na primeira semana de janeiro de 2027. (until 2027-01-07)`). Save writes it when the user gives an end, and asks for the date in one sentence when the end is vague ("por umas semanas"); digest writes it for a validity the document states. Conversations ignore a line whose date has passed, and the wiki's actions remove it when they read it, without asking (the check only proposes it, and the update leaves it): the note stays in `sources`, index words only the removed line needed leave its row, one action's removals are logged in one line and reported in one line, and a reference left empty is deleted with its index row and links, it and its sources marked `(expired)` in the log so the check reports neither old log links to it as broken nor its sources as uncited. The block's last paragraph says so (format 4), and "atualiza o wiki" replaces it in an older wiki.
- wiki: "checa o wiki" lists the lines and core items whose `until` date has passed, with file and line, found by its script at no token cost, and proposes removing them all as one fix, applied only on a yes. The checker agent leaves them to the script.

## [0.4.0] - 2026-12-07

Wikis carry their format and "atualiza o wiki" brings an older one up to date, checked by a new judge; every core rule now links to the reference that states it, and missing values are marked instead of guessed.

### Added

- wiki: the block carries its format (`<!-- projectist:format N -->`, after the language line), and "atualiza o wiki" brings an older wiki up to the current one. It copies the block and `_ref/` to `_tmp/` first, applies each format change, and a new read-only agent, `update-judge`, compares before and after, naming each sentence a rewritten paragraph of the block lost; what it finds is fixed, at most in two rounds, and what's still wrong restores the copy, with or without Git.

### Changed

- wiki: "checa o wiki" reports a core item whose linked reference doesn't state its rule, or states it more weakly or narrowly, and proposes, in order: linking the item to a reference that states it, writing the rule into the linked reference with a source that supports it, or asking the user whether the rule holds and where it came from.
- wiki: a value that a source or the user refers to without giving is marked in the reference, in the wiki's language, with where it might be (`- Colesterol HDL: (faltando: citado no laudo de outubro, que não veio)`), instead of being left out or guessed. Digest and save write the mark and offer it as a pending item, as they do gaps; in the digest, a save and "checa o wiki", a cited document and the marks it would fill are one item, named after the document. When the value arrives it replaces the mark. A wiki without marks stays valid, so there is no format change.
- wiki: the digest deletes from `_in/` a file identical byte for byte (same `shasum -a 256`) to one in `_src/`, adding no source and no reference text, and the report names the original it copies. A file that differs follows the normal flow.
- wiki: the check script reports a wiki behind the current format instead of a `_log.md` at the root, and "checa o wiki" proposes the update instead of moving the log or replacing the block's last paragraph itself. New wikis are created at the current format.
- wiki: each core item now ends with a link to the reference that states its rule, so a rule enters the core only once a reference holds it, still on the user's yes. When the core would pass 10 items, save and digest propose which ones leave, keeping health or legal restrictions first, then decisions. The check script reports a core item with no link to `_ref/`, the checker reports a serious rule a reference states that the core lacks, and "atualiza o wiki" adds the links to an older wiki (format 3), proposing to write first a rule no reference states.
- wiki: the check script also reports a reference's source that doesn't exist, a "See also" link without its link back, and a file in `_src/` that no reference lists in `sources`; the checker leaves them to the script, and "checa o wiki" proposes their fix.

## [0.3.0] - 2026-11-29

Working files and the log leave the project root: research, prototypes and downloads go to `_tmp/`, the log moves to `_ref/_log.md`, and `think` plans straight away when asked.

### Changed

- think: a request to plan, on any subject ("me ajuda a planejar…", "quero organizar como…"), now calls it and goes straight to the one-sentence confirmation and the rounds, without the clarifying phase. When another installed skill is made for planning that subject, it first asks whether to use that skill, naming it; on a no, it confirms and plans as usual.
- wiki: a new `_tmp/` folder, with its `.gitkeep`, holds working files: research by any skill, prototypes, downloaded files and drafts, each as `YYYY-mm-dd_name`. Outputs made to keep stay at the project root. The block's last paragraph says so, and the wiki's research (and `think`'s, through it) is saved to `_tmp/`; on the user's yes to digest, it moves to `_in/` and is digested. The check script reports a missing `_tmp/` and never the files inside it, and "checa o wiki" on an older wiki offers to create the folder and update the block's last paragraph, only on a yes.
- wiki: the log moves to `_ref/_log.md`, out of the project root where the outputs to keep live, with links relative to `_ref/`. The check script leaves `_`-prefixed files in `_ref/` out of the index and size checks, and reports a `_log.md` at the root; "checa o wiki" offers to move it with its links rewritten, only on a yes. Until then the flows keep writing to the root log, so there are never two logs.

## [0.2.0] - 2026-11-29

Wiki folders reach GitHub from the first push: new wikis keep a `.gitkeep` in each default folder, and the check offers to add it to older ones.

### Changed

- wiki: creating the wiki puts an empty `.gitkeep` in `_in/`, `_src/` and `_ref/`, so the folders reach GitHub from the first push, even while empty. It stays there for good, and digestion doesn't count or move it.
- wiki: the check script reports a default folder (`_in/`, `_src/`, `_ref/`) that is missing or has no `.gitkeep`, so "checa o wiki" on a wiki created before offers to create them, only on the user's yes.

## [0.1.0] - 2026-11-28

First release: the wiki skill keeps a project's context in short references indexed in CLAUDE.md, and the think skill helps think a situation through.

### Added

- think: in a project with a wiki, it offers at the end to save the summary or plan through the wiki's save flow, and its research lands in `_in/`, digested only on request. A later conversation picks up from what was saved. Without a wiki it writes no file.
- think: plans when there is something to do. After a one-sentence confirmation, it settles decisions in numbered rounds of up to five, each with a recommendation and its reason ("ok" accepts them all), and shapes the result to the situation: a next step, a plan, small experiments, or stabilizing first. Someone already decided goes straight to the confirmation, and doubt takes it back to clarifying.
- think: new skill. It helps anyone think a situation through, on any subject: it reflects more than it asks, one question at a time, tests the person's framing and offers another angle, gives no solution or plan unless asked, and offers to end with a short summary once a result arrives. On action talk it asks whether to organize how. It researches only when asked, and on signs of risk to life it stops and points to human help.
- wiki: new skill. It creates the wiki (the `_in/`, `_src/` and `_ref/` folders, `_log.md` and a block in CLAUDE.md with an opening, a core, a trigger index and an instruction to offer saving), and saves what was said in a conversation ("salva isso") into a reference by subject, with a dated note as its source. Every fixed name is in English whatever the wiki's language: a reference's fields (`updated`, `sources` and the "See also" line), and the file prefixes, keys and values of notes, research and pending items (`conversation-`, `type`, `date`, `status: open`).
- wiki: digests the files dropped in `_in/` ("digere os arquivos") into references by subject, moves each original to `_src/` with the date, asks about contradictions and offers to note what the material cites but the wiki lacks.
- wiki: a check script (`scripts/check_wiki.py`, Python standard library only) reports references missing from the index, index entries to missing files, broken links, references over 120 lines, a core over 10 items and files left in `_in/`. Digestion runs it on the references it changed.
- wiki: the full check ("checa o wiki") runs the script and the new `wiki-checker` agent, which reads only the wiki and reports contradictions, leftovers, subjects to merge or split and gaps; each finding comes with a proposed fix, applied only on the user's yes.
- wiki: notes pending items ("anota aí que…"): a GitHub issue when the project is on GitHub, otherwise a numbered file in `_issues/`. Digestion closes the item it was waiting for, and a project that gains GitHub is offered, once, to move its open items to issues.
- wiki: researches for the project ("pesquisa…") in a separate agent, so only the summary comes back, and saves its own summary with the links and the date to `_in/`; it's digested only on the user's yes. The block's fixed instruction sends research for the project to the skill.
