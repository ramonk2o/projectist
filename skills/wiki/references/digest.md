# Digest

The user asked to process what is in `_in/` ("digere os arquivos"). Everything there is digested in one run, except when `research.md` brought you here: then digest only the file it moved, and leave the others in `_in/`.

1. **List `_in/`.** When it's empty, say so and stop. Read each file. A file you can't read stays in `_in/`, named in the report.
2. **Group by subject,** choosing each subject as save does (`save.md`, step 2): what one file brings may go to several references, and several files on one subject go to one reference. Read the references each group touches, and the core.
3. **Check for conflicts** with the references and the core. Show each contradiction with both versions and their sources, and ask which holds; until the user answers, leave that statement out, digest the rest, and write it once they answer. A newer dated value of something that changes over time (an exam result, a weight) isn't a contradiction: add it with its date, keeping the earlier one.
4. **Move each original** to `_src/YYYY-mm-dd_<name>.<ext>`, named with the file's own name as a short lowercase slug, prefixed by today's date unless the name already starts with a date; then keep that one and add no other. Move it as it is: never edit, convert or rename it afterwards.
5. **Write the references:** rewrite what each source says as reference text, with dates where the material gives them. Separate facts, decisions (with the why) and preferences under their own headings when the difference matters. Add each source to `sources`, set `updated` to today, link neighbors in "See also" both ways, and split a reference that would pass 120 lines.
6. **Update the index:** a row for each new reference; new trigger words for an existing one whose content grew.
7. **Log** one line per file in `_ref/_log.md`: date, what came in, which references.
8. **Check** the references you changed: run `check_wiki.py`, in the `scripts/` folder beside this skill's SKILL.md (`../scripts/check_wiki.py` from here), with `python3`, the project folder and each changed reference as `_ref/name.md`. Fix what it reports in files you wrote in this run; for anything else, propose a fix and change it only on the user's yes. A file left in `_in/` in step 1 is already in the report.
9. **Look for gaps:** something the material cites that the wiki doesn't have (an October report mentioned in an exam, an attachment that didn't come). Offer to note each as a pending item (`pending.md`), unless an open one already covers it. When something that came in is what an open pending item was waiting for, close it (`pending.md`, Closing).
10. **Core:** propose, as one-line items, what meets the core criterion.
11. **Report** in a short list: what came in, which references were created or updated, the check's findings, the conflicts waiting for an answer, the core proposals, the gaps offered and the pending items closed.
