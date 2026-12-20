# Create the wiki

1. When another action brought you here, say first that the project has no wiki yet and you'll create one. Ask, in one sentence and in the language the user is writing in, what the project is about. When CLAUDE.md or the conversation already says it, propose that as the opening and ask for a yes or a correction. The answer's language becomes the wiki's language, kept from then on.
2. Create `_in/`, `_tmp/`, `_src/` and `_ref/`, each with an empty `.gitkeep`, and `_ref/_log.md` with its first line (`- <today>: wiki criado.`, in the wiki's language).
3. Fill the block template: `../assets/block.pt-BR.md` for a wiki in Portuguese, otherwise `../assets/block.md` with its headings, table header and last paragraph translated into the wiki's language.
   - `LANGUAGE`: the wiki's language as a tag (`pt-BR`, `en`);
   - `OPENING`: one or two sentences on what the project is, from the answer.

   Keep the two markers, the form of the language line, the format and consult lines as they are, `YYYY-mm-dd` and the order of the sections. The core and the index start empty.
4. Add the block at the end of the project's CLAUDE.md, after a blank line, or create CLAUDE.md with only the block.
5. Add the wiki's row to the map in the parent folder's CLAUDE.md, as `map.md` says. When that needs the user's yes, ask it at the end of the report below, and add the row on the yes.
6. Tell the user what you created, in a short list, and how the wiki grows: files dropped in `_in/` or documents pasted in the conversation, both digested, and "salva isso" for what is said.
