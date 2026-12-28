# projectist principles

projectist keeps the context of any kind of project (health, classes, research, creative work) in short reference files, one per subject, indexed in a block of the project's CLAUDE.md, so Claude reads each one only when a conversation needs it. It has three skills. `wiki` creates the wiki, saves what the user says, digests files dropped in `_in/` (research too, once the user says yes), records pending items, checks the wiki, updates its format and consults a sibling project's wiki. `think` helps anyone, on any subject, think a situation through in conversation, and plans when asked or when there is something to do. `interview` asks the user, in short rounds, what a goal needs, and keeps the answers in the wiki. It is for people who want richer conversations inside a project without bloating the context. It keeps no memory of its own across projects: `wiki` reads a sibling project's wiki when the user asks for it, or when the map of sibling projects in the parent folder points to it, and never writes to it. It leaves out syncing with outside tools (Notion, Drive), documenting code repositories, and therapy: `think` helps think, but doesn't diagnose or treat.

## Principles

1. **Read before writing, and write only where allowed.** Before writing, the `wiki` skill reads the CLAUDE.md block and the references it will touch. It writes only inside its block (between `<!-- projectist:inicio -->` and `<!-- projectist:fim -->`) and, in the parent folder's CLAUDE.md, only inside the map of sibling projects, which it adds there only on the user's yes; it never edits `_src/`, and never overwrites a conflict: it shows both versions and asks, unless the user already said the old one changed, and then it names the version replaced. `think` writes no file of its own: in a project with a wiki, what it keeps goes through the wiki's save and research flows. `interview` writes no file of its own either: what it keeps goes through the wiki's flows. *Why:* the user's own CLAUDE.md text and the original sources must stay intact, and a silent overwrite loses information the user can't see was lost.
2. **Mechanical checks by script, judgment by a cold agent, changes by the user's yes.** What a script can check (format, index, links, sizes, files left in `_in/`) is checked by the script; what needs judgment (contradictions, duplicates, merges, gaps, what an update lost) by an agent that reads only the wiki, not the conversation. A check points out and proposes; nothing changes without the user's approval. *Why:* a script doesn't err or spend tokens, and whoever wrote the wiki tends not to see its own contradictions.
3. **One package.** The `wiki`, `think` and `interview` skills and the wiki's agents (the checker and the update judge) ship together as one plugin and may read each other's files. *Why:* the agents exist only to serve `wiki`, and `think` serves the same conversations inside a project, keeping what they reach in that project's wiki; `interview` fills the same wiki by asking; splitting them gains nothing.
4. **Short wiki files.** A reference has at most 120 lines and the core ("Núcleo") at most 10 items, one line each. *Why:* Claude picks the right file well but reads only part of a large one poorly, and the core is loaded in every conversation.
5. **Plugin in English, wiki in the project's language.** The skills' and agent's instructions are in English. `think` talks in the person's language. The wiki's conversation and content are in the language of the user's answer to the creation question, recorded in the block and kept after. *Why:* English instructions are the sensei default and easier to share; one language per wiki keeps it from becoming a mix when a source arrives in another language.

<!-- sensei:limits
skill_tokens: 4000
description_chars: 300
-->

## Judging a proposal

- Which case does it come from, and is it real or hypothetical? Or, for a change that doesn't alter how the skill answers, what is its reason?
- Does it conflict with a principle above?
- Which skill does it fit, `wiki`, `think` or `interview`, or does it truly need a new skill or component, and which request asks for it?
- Does it keep the wiki files within their limits and the description within its budget?
