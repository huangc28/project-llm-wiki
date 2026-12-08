---
name: vault-ingest
description: Ingest a raw source into the Obsidian vault wiki. Use when the user wants to ingest or process a bookmark, URL, file, or source into existing vault notes with compounding updates.
disable-model-invocation: true
---

# vault-ingest

Thin alias for the `vault-ingest` mode in `vault-llm-wiki`.

When invoked:

1. Read the `vault-llm-wiki` skill in the same skill root.
2. Read the raw source, then discuss 3–5 key takeaways with the user (skip discussion for `Silent ingest`).
3. Read the vault's `index.md` and update existing pages first — default 5–10 pages, `Careful ingest` caps at 1–3, never past the shared 15-page hard cap.
4. Add `Updated from` provenance and contradiction flags on touched pages; create a new page only when no existing page covers the concept.
5. Mark a `raw/` bookmark `status: processed`, append an ingest entry to the vault's `log.md`, and update `index.md` with any new pages.

For `Ingest batch` and `Daily digest`, follow the core's Daily Digest steps. Never store full transcripts, dumps, secrets, or private data.
