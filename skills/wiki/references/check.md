# Check the wiki

The user asked to check the whole wiki ("checa o wiki"). The check points out and proposes; nothing changes without the user's yes.

1. **Run the script** on the whole wiki: `check_wiki.py`, in the `scripts/` folder beside this skill's SKILL.md (`../scripts/check_wiki.py` from here), with `python3` and the project folder only.
2. **Start the `wiki-checker` agent** of this plugin, at the same time, with only the project folder's path: nothing from the conversation, no summary of the wiki, no hint of what to look for, since it finds what the writer missed only by reading cold. If the session can't start agents, tell the user the review would come from the wiki's own writer, and do it yourself following `../../../agents/wiki-checker.md`.
3. **Show the findings** together, numbered, the script's first: for each one, what is wrong and the fix you propose. For a script finding, propose the fix yourself (add the missing row, fix the link, split the reference, shorten the core, create the missing folder or `.gitkeep`). When the block's last paragraph still sends research to `_in/`, the wiki predates working files: propose replacing that paragraph with the current template's (`../assets/block.pt-BR.md` for a wiki in Portuguese, otherwise `../assets/block.md` translated into the wiki's language).
4. **Ask which fixes to apply.** Apply only those, following the rules and formats in SKILL.md, and log each change in `_log.md`. A fix that needs the user's knowledge (which version holds) waits for their answer. Offer each gap as a pending item (`pending.md`), leaving out those an open GitHub issue already covers: the agent can't see them.
5. **Run the script again** when you changed anything, and report what it says.
