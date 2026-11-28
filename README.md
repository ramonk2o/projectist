# projectist

Keeps the context of any kind of project (health, classes, research, creative work) in short reference files, one per subject, indexed in the project's CLAUDE.md, so Claude reads each one only when a conversation needs it. Conversations inside the project get richer without bloating the context.

Material comes in three ways: files dropped in an `_in/` folder, things said in conversation ("save this"), and web research. Everything is digested into references by subject.

## Skills

- **`wiki`** *(planned)*: creates the wiki, saves what you say, digests files and research, records pending items and checks the wiki for broken links, contradictions and gaps.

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
