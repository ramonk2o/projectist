# projectist

A plugin that keeps any project's context in short reference files, indexed in CLAUDE.md, interviews the user to fill them, and helps think a situation through, for people who want richer conversations inside a project without bloating the context.

## Maintenance with sensei

This repository is maintained with the sensei plugin. If sensei is installed:
- creating or changing a skill, judging an issue or pull request, or auditing consistency: the `train` skill, which sends a request that needs clarification to `meditate`;
- planning a plugin, or a change that needs clarification (not settled, or more than one pull request): the `meditate` skill;
- the backlog (noting, what's next) and CHANGELOG.md: the `log` skill (`train` writes its own changelog entries);
- releasing a version: `/sensei:graduate`.

Other skills or plugins that write skills or manage these files don't apply in this repository. Without sensei, follow `docs/principles.md` and keep CHANGELOG.md in the Keep a Changelog format.

**The skills are the object of the work here, not tools.** When the conversation is about the plugin's subject (project wikis, references, digesting files, saving context, thinking a situation through), it's about improving the skills. Don't run a skill's flow unless explicitly asked to use it.

## Project facts

- **Documents:** English.
- **Principles:** `docs/principles.md`. Every change is checked against them.
- **Skills stand alone:** no: each release ships one zip of the whole plugin.
- **Validate:** sensei's check script on every change (it runs `claude plugin validate` on the last commit); `--release` at release, which adds `--profile directory`.
- **Commits:** Ramon K. <contato@ramonk.com>; no trailers.
- **Integration:** pull requests: push the branch, open the pull request and merge it with a merge commit, each on the maintainer's OK.
- **Backlog:** GitHub issues.
- **Tags:** `vX.Y.Z`.
- The original plan is in `docs/projectist-spec.md`, and the first retrieval experiment in `docs/roteiro-experimento-dossie.md`. Test the plugin on the wikis in `tests/wikis/` with `python3 tests/sandbox.py` (`run <wiki> "<request>"`): it copies the wiki to `~/.projectist-tests/`, where CLAUDE.md loads (it doesn't under `/private/tmp`), and deletes the copy afterwards. The script's tests: `python3 -m unittest discover tests`.
