# Update the wiki's format

The user asked to update the wiki ("atualiza o wiki"), or said yes when the check proposed it: the request is the yes. Read `format-changes.md`. When the wiki's format is already the current one, or newer (the plugin is older than the wiki), say so and stop.

1. **Copy first:** to `_tmp/YYYY-mm-dd_update/before/` (`-2`, `-3` when it exists), copy the block, markers included, as `block.md`, the whole `_ref/`, and `_log.md` when it is at the project root. This copy is the way back, with or without Git.
2. **Apply each entry** numbered above the wiki's format, in order, as its Update says. An entry whose change the wiki already has (its Without it doesn't match) needs nothing.
3. **Write the stamp:** `<!-- projectist:format N -->`, with the current format, on the line right after the language line, replacing an older stamp.
4. **Run the script** on the whole wiki: `check_wiki.py`, in the `scripts/` folder beside this skill's SKILL.md (`../scripts/check_wiki.py` from here), with `python3` and the project folder only. Fix what the update caused.
5. **Start the `update-judge` agent** of this plugin with only two paths: the copy's `before/` folder and the project folder. Nothing from the conversation and not what the entries changed, since it finds what the update damaged only by comparing cold. If the session can't start agents, tell the user the comparison would come from the update's own writer, and do it yourself following `../../../agents/update-judge.md`.
6. **Fix what it finds:** undo, from the copy, every piece it reports changed, lost or added that neither the stamp nor an applied entry's Update explains. Then start a new judge. After two rounds of fixes, if a piece is still wrong, restore the copy: the copied block replaces the one between the markers, `_ref/` becomes the copy's, and a copied `_log.md` returns to the root.
7. **Log it** in the log the wiki now has: date, the format before and after, or that the update was undone and why.
8. **Report** in a short list: the format before and after, what each applied entry changed, what the judge found and what you fixed, or what was left when you restored the copy. Say the copy stays in `_tmp/`, to delete when the user wants.
