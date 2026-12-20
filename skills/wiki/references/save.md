# Save

The user asked to keep something said in the conversation ("salva isso"). Save it without asking first, then show the result.

1. **Find what "isso" is:** the decision, fact or preference the user points to, usually the latest one in the conversation. When it is text that came from elsewhere, pasted or linked, and not the user's own words, digest it instead (`digest.md`, A pasted or linked document); a fact read in a sibling project's wiki (`consult.md`) is saved here, with its origin (step 4). When it could be two different things, ask which, in one sentence, and stop until they answer. "Salva tudo" covers each of them. When it holds only until an end the user gives vaguely ("por umas semanas"), ask for the date in one sentence and stop until they answer.
2. **Choose the subject:** the reference a conversation about it would open, going by the index rows (a new food restriction goes to the food reference). Create one only when no row would bring it, named for a subject broad enough to gather what comes later (`aulas`, not `duracao-das-aulas`). Read that reference and the core. Then search the other references in `_ref/` (not `_log.md`) for the key words of what you'll save and their synonyms, and read each one that has them, since a contradiction can sit in another subject's reference.
3. **Check for a conflict:** if it contradicts a reference read in step 2 or a core item, show both versions, with the date and source of the saved one, and ask which holds. When the user already said the old one changed ("agora é", "mudou"), that is the answer: don't ask. When the old one holds, save nothing and say so.
4. **Record the note** in `_src/YYYY-mm-dd_conversation-<slug>.md`, one per subject saved, adding `-2`, `-3` to the name when it exists:

   ```markdown
   ---
   type: conversation
   date: <today>
   ---
   <what was said: the user's exact words when they matter, otherwise a faithful summary of the exchange>
   ```

   For a fact from a sibling's wiki, add `origin: [<sibling's folder name>/_ref/<file>.md]` after `date` (`saude/_ref/alimentacao.md`), listing each reference it came from, and state the fact in the body as that reference gives it.

5. **Write the reference:** create it or add to it, rewriting what was said as reference text, not a quote. A value the user refers to without giving gets the mark (SKILL.md, Formats), and one given now replaces its mark. A statement the user gives with an end gets the `until` mark (SKILL.md, Formats). When the new version won in step 3, replace the old statement, in its reference. Add the note to the `sources` of each reference you write and set its `updated` to today. Link a new reference from its neighbors' "See also" and back.
6. **Update the index:** a row for a new reference; for an existing one, add trigger words a conversation about the new content would use.
7. **Log it** in `_ref/_log.md`: date, what was saved, which reference.
8. **Core:** if it meets the core criterion, propose it as a core item linking to the reference you wrote it in, and, when the core already has 10, which item leaves (SKILL.md, Core).
9. **Offer the marks you wrote** as pending items (`pending.md`, One item per missing thing), and close the one a value just given was waiting for (`pending.md`, Closing).
10. **Report** in a few lines: what was saved, in which reference and note, the old version it replaced, any core proposal, the marks and pending items offered, the expired lines removed, and any saved statement the new one puts in doubt without contradicting it (left unchanged).
