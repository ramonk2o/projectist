# The map of sibling projects

The parent folder's CLAUDE.md keeps a map: one row per sibling project with an open wiki, its subject and its folder. Claude Code loads the parent's CLAUDE.md in every conversation in a folder under it, so the map is always in context: a request by subject finds the sibling through it (`consult.md`).

The map is not a wiki. A folder has a wiki only when its own CLAUDE.md has a block between `<!-- projectist:inicio -->` and `<!-- projectist:fim -->`; the map's markers are its own. In the parent's CLAUDE.md, write only between the map's markers, never another line.

## The map

Translate the heading, the paragraph and the table header into the wiki's language, and keep the markers as they are:

```markdown
<!-- projectist:map-start -->
## Sibling projects

Folders here with a projectist wiki. When a conversation in another folder asks about one of these subjects, the projectist `wiki` skill consults that wiki, without writing to it; when a request only touches a subject and that wiki could change the answer, offer the consult in one sentence first, once per conversation.

| Subject | Folder |
|---|---|
| saúde, exames, remédios, alimentação | `saude/` |
<!-- projectist:map-end -->
```

A row's subject is the words a conversation would use for the project, as in an index row, taken from its opening; its folder is the folder's name in backticks, ending in `/`. A closed wiki (`<!-- projectist:consult closed -->`) has no row.

## Writing to it

- **Adding a row:** when the parent's CLAUDE.md has no map, ask first, in one sentence naming that file, whether to add one so the projects beside this one find it by subject. On a yes, add the map at the end of that file, after a blank line, or create the file with only the map. On a no, write nothing there and say this wiki stays out of the map; the no holds for this wiki, so only its check asks again, and creating another wiki under the same parent asks for its own row. When the map exists, add the row without asking.
- **Removing a row:** remove only the row; the map stays, even empty.
