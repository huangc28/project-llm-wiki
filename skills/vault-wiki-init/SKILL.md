---
name: vault-wiki-init
description: Bootstrap the compounding LLM wiki architecture into an Obsidian vault. Use when the user says "vault wiki init" or wants Claude Code to install the vault control files (a Codex/Claude entrypoint, schema, note-taking principles, a seeded index, and an append-only log) from the single-source templates, verify the global vault skills are present, and build the vault skeleton without silently overwriting existing files.
---

# Vault Wiki Init

Bootstrap the compounding LLM wiki workflow into an Obsidian vault. This is the
init procedure for the `vault-llm-wiki` core: it builds the vault skeleton with
the helper, installs the control files from the core's single-source templates,
and verifies that the global vault skills are present.

It writes, at the vault root:

- `AGENTS.md` — Codex entrypoint that points agents to `CLAUDE.md`
- `CLAUDE.md` — the vault schema and operating contract
- `AI Note-Taking Principles.md` — the mind-map note style guide
- `index.md` — a seeded catalog, read first on every query
- `log.md` — an append-only operation log

It does **not** copy the maintenance skills into the vault. `vault-ingest`,
`vault-query`, and `vault-lint` are globally installed skills backed by the
`vault-llm-wiki` core; this procedure verifies they are present instead of
re-inlining drift-prone copies.

## Trigger

- `vault wiki init`

## Operating Rules

- Plain Claude Code only. Do not rely on OMC, npm, external packages, or
  vault-specific MCP tools — normal filesystem and shell operations only.
- Treat all paths as absolute filesystem paths; use today's date as `YYYY-MM-DD`.
- Never silently overwrite a target file that existed before this bootstrap —
  back it up or abort. Files the bootstrap itself writes in sequence may be
  finalized from the templates.

## Protocol

### Step 1: Ask for the vault path

Ask exactly:

`What is the absolute path to your Obsidian vault? (e.g. /Users/yourname/Documents/notes)`

Wait for the answer before doing anything else.

### Step 2: Validate

- If the path does not exist: `Error: vault path does not exist: <path>` and stop.
- If it exists but is not a directory: `Error: path is not a directory: <path>`
  and stop.

### Step 3: Verify the global vault skills

Confirm the `vault-llm-wiki` core and its `vault-ingest`, `vault-query`, and
`vault-lint` aliases are installed in the same skill root as this skill. If any
are missing, stop and tell the user to install the Project LLM Wiki engine
skills first. Do not write vault-local copies of the maintenance skills.

### Step 4: Protect existing files

Check whether any of `AGENTS.md`, `CLAUDE.md`, `AI Note-Taking Principles.md`,
`index.md`, or `log.md` already exist at the vault root. If any do, list them and
ask exactly:

`Found existing [files]. Back them up as .bak before proceeding? (yes/no)`

- `yes` → rename each found file in place by appending `.bak`; if a `.bak`
  target already exists, stop and report the conflict instead of overwriting it.
- `no` → stop and explain the bootstrap was aborted to avoid overwriting files.

### Step 5: Build the vault skeleton

Run the helper to create the directory skeleton idempotently:

`project-wiki init --profile vault --root <vault>`

This creates the content directories (`projects/`, `daily_notes/`, `raw/`,
`Ideas/`, `skills/`) and seeds `index.md` and `log.md`. Use
`project-wiki init --profile vault --root <vault> --dry-run` to preview without
writing anything. Re-running is a no-op on paths that already exist.

### Step 6: Install the control files from the core templates

Write the five control files from the single-source templates in the
`vault-llm-wiki` skill (`assets/templates/vault/`) — the same maintained source
the core documents — filling the bootstrap placeholders:

- Replace `<ABSOLUTE_VAULT_PATH>` with the vault path (in `AGENTS.md`, `CLAUDE.md`).
- Replace `<TODAY>` with today's date.
- For `index.md`: crawl the vault (excluding hidden files/dirs and the control
  files), group entries into the template's sections, replace `<TOTAL_PAGES>`
  with the indexed count, and write `- None yet` for any empty section.
- For `log.md`: fill the bootstrap entry's created-file and created-directory
  bullets (`- None created` when none), and `<TOTAL_PAGES>`.

Do not restate the template contents here — copy them from the core so the
bootstrap and the core never drift.

### Step 7: Confirm

Print a summary: the vault path, the files and directories created, the global
skills verified (`vault-ingest`, `vault-query`, `vault-lint`), the total pages
indexed, and next steps (try a query, ingest a source, run `Lint the vault`).

## Verification Checklist

- The vault path exists and is a directory.
- The global vault skills were verified present; no vault-local skill copies were
  written.
- Pre-existing control files were backed up or the run was aborted.
- `AGENTS.md`, `CLAUDE.md`, `AI Note-Taking Principles.md`, `index.md`, and
  `log.md` exist and match the core templates with placeholders filled.
- `index.md`'s count matches the crawl; `log.md` has today's bootstrap entry.

## Related

- `../vault-llm-wiki/SKILL.md` — the core init/ingest/query/lint protocol
- `../vault-llm-wiki/assets/templates/vault/` — single-source control-file templates
