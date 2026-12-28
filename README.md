# projectist

**Give Claude a memory for your project, let it interview you to fill it, and think things through together.**

projectist is a plugin for [Claude Code](https://claude.com/claude-code). It works on any kind of project, not just code: your health, a class you teach, a research topic, a book, a move abroad, a small business.

It does three things:

- 📚 **`wiki`** keeps what matters about the project in short notes, one per subject, so Claude remembers it next time without rereading everything.
- 🧭 **`think`** helps you think a situation through in a calm conversation that listens more than it talks, and makes a plan with you when you ask or when there's something to do.
- 🎤 **`interview`** asks you about a topic in short rounds and keeps your answers in the wiki, so Claude knows them when you need them.

## Why

Long conversations get messy. You explain the same background again, paste the same files again, and Claude either forgets things or gets slow and expensive carrying everything around.

projectist fixes that the way a good notebook does. Each subject gets its own short page. A table of contents in the project's `CLAUDE.md` (the file Claude reads at the start of every conversation) tells Claude which page to open for what. So Claude reads your notes on blood tests when you talk about blood tests, and leaves them closed when you talk about lunch.

## Install

In Claude Code:

```
/plugin marketplace add ramonk2o/projectist
/plugin install projectist@projectist
```

Then open the folder of a project and just talk. You don't need to learn any commands.

## The wiki

### Start one

Open your project's folder and ask:

> Create a wiki for this project.

Claude asks, in one sentence, what the project is about, and sets up a few folders:

```
CLAUDE.md     the table of contents (projectist only touches its own block)
_in/          drop files here to be digested
_tmp/         working files: research, prototypes, downloads, drafts
_src/         the originals, kept as they came, dated
_ref/         the notes, one per subject, and _log.md, a diary of what changed, one line per event
```

The wiki speaks your language: it's written in whatever language you answered in.

### Feed it

Material comes in four ways:

| You... | Claude... |
|---|---|
| drop files in `_in/` (PDFs, notes, transcripts) and say **"digest the files"** | reads them, files what matters under the right subjects, and moves the originals to `_src/` |
| paste a document (an e-mail, a report) or give a Google Drive or Claude Docs link, and say **"save this"** | keeps the text whole in `_in/` and digests it alone, the same way |
| say **"save this"** during a conversation | saves the decision, fact or preference you just talked about |
| ask **"research…"** | searches the web separately, leaves the result in `_tmp/`, and digests it only when you say so |

Every note points back to where each fact came from. When a new source disagrees with an old one, Claude shows you both and asks which is right, instead of quietly overwriting.

What holds only until a date ("I'll be in Itupeva the first week of January") is saved with its end date, and Claude ignores it once that date has passed; the next time the wiki reads that note, it removes it.

### Keep it tidy

- **"note that the exam is missing"** keeps a pending item, as a GitHub issue if the project uses GitHub, or as a small file in `_issues/` if not. **"what's pending?"** lists the open ones, oldest first, without changing anything.
- **"check the wiki"** runs a full check: a script looks for broken links, missing pieces and notes past their end date, and a separate reviewer that reads only the wiki (not your conversation) suggests what to merge, split, fix or fill in.
- **"update the wiki"** brings a wiki made with an older version of projectist up to the current format. Claude copies the wiki to `_tmp/` first, and when the update moves content between files, a separate reviewer compares before and after, so nothing is lost; if something still is, the copy goes back.

### Look into a sibling project

Keep your projects as folders under the same parent folder, and one can read another's wiki. In your recipes project, say **"take into account what's in the Health wiki"**: Claude finds the `Health/` folder beside it, opens only the notes that matter for the request, and names the project and note behind each fact it brings. It never changes the other wiki; what you want to keep comes in through **"save this"**, with where it came from. Each new wiki also gets a row in a map of your projects in the parent folder's CLAUDE.md (Claude asks before writing there the first time), so from any project you can ask by subject, **"what do I know about my health?"**, and Claude finds the right one; when a request only touches another project's subject, it offers to look there first. A wiki can close itself to this: ask Claude to close it, and its block's consult line becomes `closed` and its row leaves the map.

### What a note looks like

```markdown
---
updated: 2026-11-27
sources: [_src/2026-11-20_blood-test.pdf, _src/2026-11-27_conversation-vitamin-d.md]
---
# Vitamin D

- Last result: 22 ng/mL (Nov 20, 2026), below the ideal range.
- Decision: retest in March, after three months of supplements, because the doctor wants to see the trend first.

See also: [Exams](exams.md)
```

And its line in the table of contents, written as the words a conversation would use:

```markdown
| vitamin D, sun, supplements | [vitamin-d.md](_ref/vitamin-d.md) |
```

## Think

Sometimes you don't need an answer, you need to get your head straight. Start with something like:

> I need to think about whether to take this job offer.

or call it directly with `/projectist:think`.

What to expect:

- It **reflects back** what it understood and asks **one question at a time**.
- It **doesn't jump to advice**. It may gently offer another way to look at things, and offers to stop once something becomes clear, decided or accepted.
- **When there's something to do** and you want to, or as soon as you ask it to plan ("help me plan…"), it plans with you in short rounds of decisions. Each comes with a recommendation and its reason, and a plain **"ok"** accepts them all. The plan fits the situation: a single next step, a fuller plan, or small experiments to try.
- It **researches only when you ask**, or when you accept its offer.
- **In a project with a wiki**, it offers at the end to save what became clear, decided or planned, so next time you pick up where you left off.
- It **brings in another project's context** when you ask for it ("take into account what's in the Health wiki"), and when the map of your projects points to one that touches the subject, it asks you first.

`think` is not a therapist. On signs of risk to life, it stops and points you to human help (in Brazil, CVV at 188). It doesn't diagnose or treat.

## Interview

Some of what Claude needs to know is only in your head. Ask it to interview you:

> Interview me about travel, so you know what to suggest when I'm planning a trip.

or call it directly with `/projectist:interview`. It never starts an interview on its own.

What to expect:

- It **reads your notes first** and doesn't ask what they already answer.
- It **shows the goal and a short list** of what it needs to know. You can cut or add items, skip a question, or stop at any time.
- It asks **3 or 4 questions at a time**: multiple choice for tastes and choices, open questions for facts only you know. Your answers shape the next round.
- If a **document** may already answer part of it, like an org chart, it asks for that first.
- It **saves after each round** in the wiki. Before saving your impressions about people, it warns you once that others may read the folder, and you decide whether they go in.
- **Without a wiki**, it offers to create one. If you say no, it still interviews you and ends with a summary in the conversation.

## An example

Ana keeps a folder for her health. A month in, it looks like this:

```
health/
├── CLAUDE.md
├── _in/
├── _tmp/
├── _src/   2026-11-20_blood-test.pdf, 2026-11-27_conversation-vitamin-d.md, …
└── _ref/   _log.md, exams.md, vitamin-d.md, sleep.md, food.md
```

1. **She gets new test results**, drops the PDF in `_in/` and says *"digest the files"*. Claude updates `exams.md` and `vitamin-d.md`, notices the iron result is new and starts `iron.md`, and adds a line to the log.
2. **A week later she asks** *"what should I eat this week?"*. Claude opens `food.md` and `iron.md`, because the table of contents says so, and suggests meals that fit what's already known. It never opens `sleep.md`.
3. **She's unsure** whether to see a specialist. She says *"help me think this through"*. `think` asks what's weighing on her, she realizes the real worry is cost, and they agree on one small step: call her insurance first. Claude offers to save that, and she says yes.
4. **Next month**, in a brand new conversation, Claude already knows about the iron, the plan to call the insurance, and why.

## How it's built

The plugin is maintained with [sensei](https://github.com/ramonk2o/sensei). Its rules are in [docs/principles.md](docs/principles.md), and the planned work is in the [issues](https://github.com/ramonk2o/projectist/issues). Changes are listed in the [CHANGELOG](CHANGELOG.md).

## Contributing

Found a case where a skill did the wrong thing? Open an issue with what you asked, what the skill did, and what it should have done.

## License

[MIT](LICENSE)
