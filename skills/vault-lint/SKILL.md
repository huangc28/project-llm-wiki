---
name: vault-lint
description: Health check the Obsidian vault wiki. Use when the user wants a vault lint, structural health check, semantic contradiction scan, or vault hygiene report.
disable-model-invocation: true
---

# vault-lint

Thin alias for the `vault-lint` mode in `vault-llm-wiki`.

When invoked:

1. Read the `vault-llm-wiki` skill in the same skill root.
2. For the structural pass, run `project-wiki lint --profile vault --root <vault>` (add `--json` for parseable output) for the deterministic checks it implements — broken wikilinks, index gaps, and oversized / stale / secret-like files — then complete it with the core's remaining structural checks: orphan pages and stale unread `raw/` bookmarks.
3. For the semantic pass, follow the core's lint mode: contradictions, missing cross-references, pruning candidates, stale claims, data gaps, and 3–5 suggested investigations.
4. Reindex from the core's lint mode when the user asks to reindex the vault.
5. Keep lint read-only, and report errors before warnings.

Append a lint entry to the vault's `log.md` after every run (issue counts by category and the mode used).
