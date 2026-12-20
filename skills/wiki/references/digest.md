# Digest

The user asked to process what is in `_in/` ("digere os arquivos"). Everything there is digested in one run, except when `research.md` or a pasted or linked document (below) brought you here: then digest only the file it put in `_in/`, leave the others there, and name them in the report.

## A pasted or linked document

Text that came from elsewhere (an e-mail, a report, someone's message), pasted in the conversation or given as a link, is a document, whatever the user called it ("salva isso", "digere isso"). The user's own words stating something, typed or pasted (a message they wrote), are a save (`save.md`). When you can't tell, take it as a document and say so in the report.

- **A link:** open it only with a session tool that returns the document whole (Google Drive, Claude Docs), never one that returns a summary of a page. Without one, or when the tool returns only part of it, write nothing: ask for the file in `_in/` or the text pasted in the conversation, and stop.
- **Write it** to `_in/<slug>.md`, a short lowercase slug of what it is (`email-orientadora`), adding `-2`, `-3` when the name exists: the text whole, as pasted or as the tool returned it, with nothing added, cut or summarized.
- **Digest that file alone** with the steps below. Its log line says it was pasted, or gives the link.

## Steps

1. **List `_in/`,** or take only the file to digest alone (above). When it's empty, say so and stop. Read each file. A file you can't read stays in `_in/`, named in the report.
2. **Drop copies.** Compare each file's `shasum -a 256` with those of the files in `_src/`. One that matches is a copy of that original: delete it from `_in/`, take it no further, and name the `_src/` file it copies in the report, without a log line. When no file is left, go to the report. A file that differs follows the steps below, even when its name is the same.
3. **Group by subject,** choosing each subject as save does (`save.md`, step 2): what one file brings may go to several references, and several files on one subject go to one reference. Read the references each group touches, and the core.
4. **Check for conflicts** with the references and the core. Show each contradiction with both versions and their sources, and ask which holds; until the user answers, leave that statement out, digest the rest, and write it once they answer. A newer dated value of something that changes over time (an exam result, a weight) isn't a contradiction: add it with its date, keeping the earlier one.
5. **Move each original** to `_src/YYYY-mm-dd_<name>.<ext>`, named with the file's own name as a short lowercase slug, prefixed by today's date unless the name already starts with a date; then keep that one and add no other. Move it as it is: never edit, convert or rename it afterwards.
6. **Write the references:** rewrite what each source says as reference text, with dates where the material gives them. A value the material refers to without giving gets the mark (SKILL.md, Formats), and one that arrives replaces its mark. A statement the material says holds only until a date (a validity, a period) gets the `until` mark (SKILL.md, Formats). Separate facts, decisions (with the why) and preferences under their own headings when the difference matters. Add each source to `sources`, set `updated` to today, link neighbors in "See also" both ways, and split a reference that would pass 120 lines.
7. **Update the index:** a row for each new reference; new trigger words for an existing one whose content grew.
8. **Log** one line per file in `_ref/_log.md`: date, what came in, which references.
9. **Check** the references you changed: run `check_wiki.py`, in the `scripts/` folder beside this skill's SKILL.md (`../scripts/check_wiki.py` from here), with `python3`, the project folder and each changed reference as `_ref/name.md`. Fix what it reports in files you wrote in this run; for anything else, propose a fix and change it only on the user's yes. A file left in `_in/` in step 1 is already in the report.
10. **Look for gaps:** each mark you wrote in step 6, and anything else the material cites that the wiki doesn't have (an October report mentioned in an exam, an attachment that didn't come). Offer them as pending items (`pending.md`, One item per missing thing). When something that came in is what an open pending item was waiting for, close it (`pending.md`, Closing).
11. **Core:** propose what meets the core criterion, each as a core item linking to the reference you wrote it in, and, when they would pass 10 items, which ones leave (SKILL.md, Core).
12. **Report** in a short list: what came in, each copy dropped with the original it copies, which references were created or updated, the check's findings, the conflicts waiting for an answer, the core proposals, the marks written, the expired lines removed, the gaps offered, the pending items closed, the files left in `_in/`, and a pasted text taken as a document in doubt.
