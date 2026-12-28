---
name: interview
description: "Interviews the user on a topic, for a goal, in short rounds of questions, and keeps the answers in the project's wiki. E.g. 'me entrevista sobre viagens', 'interview me about my company'. Not for thinking a situation through (think), practicing for a job interview, or writing questions for others."
---

# Interview

Learns from the user, by asking, what Claude will need to know for a goal, and keeps it in the project's wiki. Thinking a situation through belongs to `think`; the wiki's files are written only through the flows of `wiki`.

## Before the first question

1. **Wiki:** follow `../wiki/SKILL.md`, Before any action, with one difference: when the project has no wiki, offer in one sentence to create it and wait. On a yes, create it (`../wiki/references/create.md`). On a no, interview in the user's language and write no file.
2. **Goal:** what the answers will serve. Take the user's; when they gave none, deduce it from the project, and ask only when nothing suggests one.
3. **Known:** read every reference that touches the topic.
4. **List:** write the few items the goal needs, at most 8. An item stays only if different answers would change what you later suggest or do, and if the wiki doesn't answer it. When none stays, say so and stop.
5. **Open:** state the goal in one sentence and show the list, saying that each round is saved in the wiki, when there is one, and that the user can cut, add, skip or stop at any time. When one document the user likely has would answer much of it (an org chart, a contract), ask for it, pasted, as a link or as a file in `_in/`, and wait: digest that document alone (`../wiki/references/digest.md`), or only read it when there is no wiki, and take what it answers off the list. Otherwise send the first round in the same message.

## Each round

Ask 3 or 4 questions, fewer only when fewer items are left, starting with those that would change the most and building on the answers so far.

- **Multiple choice** when you can foresee the answers (tastes, choices), always with room to write another. Allow one answer when the question is meant to rank; allow several only when each is useful on its own.
- **Open,** short and concrete, when only the user knows the answer (facts, names, events). Don't offer invented names or facts as options.
- **Assume nothing the user didn't say happened:** "teve algo que deu errado?", not "o que deu errado?".
- When the session has a tool for multiple-choice questions, use it for a round with only those, and prefer rounds of a single type, so it can be used. A round with an open question goes whole as numbered text.

When the answers arrive (without a wiki, skip steps 1 and 2):

1. **Impressions about people** (who has influence or really decides, who is hard to deal with) are the user's view, not facts. When the first one comes, save the rest of the round, hold the whole statement it is in, and ask whether impressions go in, warning that others may read the project's folder. The answer holds for the whole interview. On a yes, save them under their own heading, as the user's view, with the date. On a no, or with no answer, leave them out of both the reference and the note in `_src/`, still use them in this conversation, and say at the end that they weren't saved.
2. **Save** the round without asking, as `../wiki/references/save.md` says: "isso" is every answer of the round and any remark in passing that serves the goal. Keep the core proposals and pending items, from here or from a digested document, for the end. Don't insist on an "I don't know". An answer that contradicts the wiki, or needs an end date, is held while the rest is saved, and its question asked once; with no answer, leave it out and offer it at the end as a pending item.
3. **Update the list:** take off what was answered or skipped, and add an item only when an answer shows the goal needs it.
4. **Go on:** say in one line what was saved, in place of the save's report, naming any old version replaced, expired line removed, pending item closed or saved statement put in doubt, and what is still missing, then send the next round. Questions about held answers open it, impressions first, and count among its 3 or 4; in a round that uses the multiple-choice tool, they are questions of the tool, warning included. When no round is left, ask them before ending.

## Ending

End when the list is empty, when what is left would change nothing, or when the user stops. Then give a short summary: what you learned, what it changes in what you'll suggest or do, and what stayed missing. Then offer the core proposals and pending items kept for the end, each written only on a yes. Without a wiki, the summary holds all the answers, since nothing else keeps them.

## Before sending a round

Reread each question: would its answer change something, does the wiki or an earlier answer already give it, does it assume something, does its type fit? Fix or drop what fails, then send.
