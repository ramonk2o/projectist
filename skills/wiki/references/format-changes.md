# Format changes

A wiki's format is the number in its block's `<!-- projectist:format N -->` line, right after the language line; a block without that line is format 0. Each heading below is one format, in order, and the last one is the current format: `check_wiki.py` reads it from there, and both block templates in `../assets/` carry it. A new format is one new entry at the end, with the templates' stamp moved to its number.

Each entry says what changed, how to recognize a wiki that doesn't have it yet, what the update (`update.md`) does, and whether that update moves content: yes when it moves or rewrites text the wiki holds, no when it only adds a folder or replaces text that came from a block template. The update starts its judge only when an entry it applied says yes.

The consult line (`<!-- projectist:consult open -->`, `consult.md`) is no format: a block without it is open to sibling projects, as one with `open` is, so no update adds it and the format number stays.

## Format 1

- **What changed:** working files (research by any skill, prototypes, downloaded files, drafts) go to `_tmp/`, and the block's last paragraph says so.
- **Without it:** `_tmp/` is missing, or the block's last paragraph sends research to `_in/` instead of working files to `_tmp/`.
- **Update:** create `_tmp/` with its `.gitkeep`, and replace the block's last paragraph with the current template's (`../assets/block.pt-BR.md` for a wiki in Portuguese, otherwise `../assets/block.md` translated into the wiki's language).
- **Moves content:** no.

## Format 2

- **What changed:** the log lives in `_ref/_log.md`, with links relative to `_ref/`.
- **Without it:** `_log.md` at the project root.
- **Update:** move it to `_ref/_log.md`, rewriting each link relative to `_ref/` (`_ref/exames.md` becomes `exames.md`, `_src/x.pdf` becomes `../_src/x.pdf`).
- **Moves content:** yes.

## Format 3

- **What changed:** each core item ends with a link to the reference that states its rule, as SKILL.md's Core item format shows.
- **Without it:** a core item with no link to `_ref/`.
- **Update:** end each item with a link to the reference that states its rule, changing nothing else in the line. Leave an item that no reference states as it is, and in the report propose writing its rule into the reference of its subject. Only on the user's yes, write it as `save.md` does from step 2, citing the note in `_src/` that already holds the rule instead of a new one when there is one, and add the link.
- **Moves content:** yes.

## Format 4

- **What changed:** a line or core item that holds only until a date ends with the `until` mark (SKILL.md, Formats), and the block's last paragraph says to ignore it once the date has passed.
- **Without it:** the block's last paragraph has no `until` sentence.
- **Update:** replace the block's last paragraph with the current template's (`../assets/block.pt-BR.md` for a wiki in Portuguese, otherwise `../assets/block.md` translated into the wiki's language).
- **Moves content:** no.
