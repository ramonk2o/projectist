# Consult a sibling project

The user asks for another project's context from inside this one, by its name ("considera o que está no wiki de Saude") or by its subject ("o que eu sei sobre minha saúde?"), or says yes to the consult the map offers (`map.md`). A sibling is a folder under this project's parent folder whose CLAUDE.md has a projectist block. A sibling's wiki is read-only: write nothing in its folder, not even what the Rules for every action write on reading (expired lines, the log).

## Finding the sibling

- **By folder name:** list the folders under the parent folder whose CLAUDE.md has `<!-- projectist:inicio -->`, and match the name the user gave, ignoring case and accents ("Saude" finds `saúde/`). A folder whose name is that name, so compared, wins over one that only contains it. When two could match, ask which, naming both, and stop until the user answers. When none does, say so and name the siblings that have a wiki.
- **By subject:** when the user names a subject, not a project, match it against the subjects of the map's rows in the parent folder's CLAUDE.md (`map.md`), leaving out this project's own row. When two rows could match, ask which, naming both, and stop until the user answers. When none does, or there is no map, say so and name the siblings that have a wiki.

## Reading it

1. Read the sibling's block. When it has the line `<!-- projectist:consult closed -->`, use nothing from its block and read nothing else there: say the project is closed to consultation from other projects, and answer from this wiki alone, when there is one.
2. Read only the references whose index rows match the request, with paths relative to the sibling's folder. Skip each line and core item whose `until` date is before today, leaving it in place.
3. Apply the sibling's core items that touch the request, as a conversation in that project would.
4. When this project has a wiki, read its references for the request too, as its index says: the answer weighs both projects.

## Answering

After each fact that came from the sibling, name its project and reference, e.g. "(Saude, `_ref/alimentacao.md`)", so the user can tell it from this wiki's facts. When a fact is worth keeping here, offer to save it; on a yes, save it with `save.md`. The consult itself adds no line to this wiki's log.

## Closing this wiki

When the user asks to close this wiki to consultation from other projects, set its block's consult line to `<!-- projectist:consult closed -->`, or to `open` to reopen it; a block without the line is open, so add it after the format line, or after the language line when there is none. Log the change. Closing also removes this wiki's row from the parent's map, and reopening adds it back, as `map.md` says.
