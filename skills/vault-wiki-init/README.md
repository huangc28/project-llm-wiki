# vault-wiki-init

`vault-wiki-init` bootstraps the compounding LLM wiki architecture into an Obsidian vault. It is the init procedure for the `vault-llm-wiki` core.

It builds the vault skeleton with the helper (`project-wiki init --profile vault`), installs the control files from the core's single-source templates (`vault-llm-wiki/assets/templates/vault/`), and verifies the global vault skills are present. It protects any existing target files by asking to back them up as `.bak` before writing.

## Trigger

Use this exact phrase:

`vault wiki init`

## What it creates

- `AGENTS.md` so Codex-class agents know to read `CLAUDE.md`
- `CLAUDE.md` for vault-wide operating rules and schema
- `AI Note-Taking Principles.md` for note-writing rules
- `index.md` as the orientation map for vault queries
- `log.md` as the append-only history of bootstrap, ingest, query, lint, and reindex operations
- the content directories: `raw/`, `projects/`, `daily_notes/`, `Ideas/`, `skills/`

It does **not** write vault-local copies of the maintenance skills. `vault-ingest`, `vault-query`, and `vault-lint` are globally installed skills backed by the `vault-llm-wiki` core; the bootstrap verifies they are present instead of re-inlining drift-prone copies.

## Companion skills (global)

- `vault-ingest`: updates existing notes first, supports `Silent ingest`, `Careful ingest`, `Ingest batch`, daily digest generation, entity pages, and source summary pages
- `vault-query`: answers questions from vault knowledge with `[[wikilink]]` citations and broad-search fallback
- `vault-lint`: runs structural or semantic lint, and supports `Reindex the vault`

## Example result

```text
your-vault/
├── AGENTS.md
├── CLAUDE.md
├── AI Note-Taking Principles.md
├── index.md
├── log.md
├── raw/
├── projects/
├── daily_notes/
├── Ideas/
└── skills/
```

After setup, Claude Code or Codex can:

- ingest new sources into existing notes instead of scattering new files
- answer questions by reading `index.md` first and citing vault pages
- run lint or reindex passes to keep the wiki coherent over time
