# Create the wiki

1. Ask, in one sentence and in the language the user is writing in, what the project is about. When CLAUDE.md or the conversation already says it, propose that as the opening and ask for a yes or a correction. The answer's language becomes the wiki's language, kept from then on.
2. Create `_in/`, `_src/` and `_ref/`, and `_log.md` with its first line (`- 2026-11-28: wiki criado.`, in the wiki's language).
3. Fill `../assets/block.md`:
   - `LANGUAGE`: the wiki's language as a tag (`pt-BR`, `en`);
   - `OPENING`: one or two sentences on what the project is, from the answer;
   - the headings, the table header and the last paragraph, in the wiki's language. In Portuguese:

     ```markdown
     ## Núcleo (sempre vale)

     ## Índice

     | Quando a conversa envolver... | Leia |
     |---|---|

     ## Mantendo o wiki

     Quando a conversa trouxer uma decisão, um fato ou uma preferência que valha guardar, ofereça salvar no wiki. Quando faltar algo de que o projeto precisa, ofereça anotar como pendência. Só aja com um sim. Salve as saídas de trabalho feitas para o usuário (textos, aulas, apresentações) na raiz do projeto como `YYYY-mm-dd_nome`, fora do índice.
     ```

   Keep the two markers, the language line and `YYYY-mm-dd` exactly as they are, and the sections in that order. The core and the index start empty.
4. Add the block at the end of the project's CLAUDE.md, after a blank line, or create CLAUDE.md with only the block. Change nothing else in it.
5. Tell the user what you created, in a short list, and how the wiki grows: files dropped in `_in/`, and "salva isso" in a conversation.

When the wiki was created on the way to another action, go on with that action once the user answers.
