# projectist

Keeps the context of any kind of project (health, classes, research, creative work) in short reference files, one per subject, indexed in the project's CLAUDE.md, so Claude reads each one only when a conversation needs it. Conversations inside the project get richer without bloating the context.

Material comes in three ways: files dropped in an `_in/` folder, things said in conversation ("save this"), and web research. Everything is digested into references by subject.

It also helps you think a situation through, on any subject, in a conversation that listens more than it asks and plans only when there is something to do.

## Skills

- **`wiki`**: one skill for the whole wiki:
  - creates it;
  - saves what you say ("save this");
  - digests the files you drop in `_in/`, then checks the references it changed with a script;
  - researches on the web in a separate agent and saves the result to `_in/`, digested only when you say so;
  - notes pending items, as GitHub issues or, without GitHub, files in `_issues/`;
  - checks the whole wiki on request ("check the wiki"), with the script and an agent that reads only the wiki.
- **`think`**: helps you think something through ("I need to think about…", `/projectist:think`):
  - reflects back what it understood, asks one thing at a time, and gently offers another angle;
  - offers no solution or plan unless asked, and offers to stop once something is clear, decided or accepted;
  - when there is something to do and you want to, plans with you in short rounds of decisions, each with a recommendation and its reason ("ok" accepts them all), shaped to the situation: a next step, a plan, or small experiments to try;
  - researches only when asked or when you accept its offer;
  - in a project with a wiki, offers at the end to save what became clear, decided or planned, and saves its research to `_in/`, as the `wiki` skill does;
  - on signs of risk to life, stops and points to human help (in Brazil, CVV, 188). It doesn't diagnose or treat.

## Agents

- **`wiki-checker`**: reads only the wiki, without the conversation, and proposes fixes for contradictions, leftovers, subjects to merge or split, and gaps. Started by the `wiki` skill's full check.

## Install

```
/plugin marketplace add ramonk2o/projectist
/plugin install projectist@projectist
```

## How it's built

The plugin is maintained with sensei. Its rules are in [docs/principles.md](docs/principles.md), and the work planned is in the [issues](https://github.com/ramonk2o/projectist/issues).

## Contributing

Open an issue with what you asked, what the skill did and what it should have done.

## License

[MIT](LICENSE)
