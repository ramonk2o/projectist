# Changelog

All notable changes to this plugin are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html),
applied to how the skills behave.

## [Unreleased]

### Added

- wiki: new skill. It creates the wiki (the `_in/`, `_src/` and `_ref/` folders, `_log.md` and a block in CLAUDE.md with an opening, a core, a trigger index and an instruction to offer saving), and saves what was said in a conversation ("salva isso") into a reference by subject, with a dated note as its source.
- wiki: digests the files dropped in `_in/` ("digere os arquivos") into references by subject, moves each original to `_src/` with the date, asks about contradictions and offers to note what the material cites but the wiki lacks.
