# projectist

Keeps the context of any kind of project (health, classes, research, creative work) in short reference files, one per subject, indexed in the project's CLAUDE.md, so Claude reads each one only when a conversation needs it. Conversations inside the project get richer without bloating the context.

Material comes in three ways: files dropped in an `_in/` folder, things said in conversation ("save this"), and web research. Everything is digested into references by subject.

## Skills

- **`wiki`**: creates the wiki, saves what you say ("save this") and digests the files you drop in `_in/`, then checks the references it changed with a script, and checks the whole wiki on request ("check the wiki"), with the script and an agent that reads only the wiki, for contradictions, leftovers and gaps. It also notes pending items, as GitHub issues or, without GitHub, files in `_issues/`. Web research for the project is done in a separate agent and saved to `_in/`, digested only when you say so.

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
