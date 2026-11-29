# Research

The user asked to research something for the project ("pesquisa a melhor forma de estruturar uma aula desse tipo"). Every research this action does is saved to `_tmp/` with the other working files, and it's digested only on the user's yes.

1. **Research in a subagent,** so only its summary comes back to the conversation. Give it the question, the block's opening and what the references it needs already say, and ask for a summary in its own words, never copied pages, in the wiki's language, with the links it used. If the session can't start agents, research yourself.
2. **Save the result** to `_tmp/YYYY-mm-dd_research-<slug>.md`, with today's date and a short lowercase slug of the question, adding `-2`, `-3` when the name exists:

   ```markdown
   ---
   type: research
   date: <today>
   question: <the question, as the user asked it>
   ---
   <the summary>

   ## Links
   - [<page title>](<url>)
   ```

3. **Log it** in `_log.md`: date, the question, the file saved in `_tmp/`.
4. **Answer** with the summary, say where it was saved, and offer to digest it. Only if the user says yes, move the file to `_in/` and digest it (`digest.md`), that file alone: other files waiting in `_in/` stay for a digest the user asks for.
