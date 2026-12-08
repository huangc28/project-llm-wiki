---
name: vault-query
description: Answer questions by synthesizing knowledge from the Obsidian vault wiki. Use when the user asks what they know about a topic, wants a synthesis, or wants connections across notes.
disable-model-invocation: true
---

# vault-query

Thin alias for the `vault-query` mode in `vault-llm-wiki`.

When invoked:

1. Read the `vault-llm-wiki` skill in the same skill root.
2. Read the vault's `index.md` first, then read the relevant pages, following wikilinks as needed for deeper context.
3. Synthesize with inline `[[wikilink]]` citations — lead with the direct answer, use mind-map structure (headers, bullets) not long prose, and surface contradictions or gaps.
4. If the index has no match, fall back to a broad vault search before concluding there is no coverage.
5. Offer to file a valuable synthesis that is not yet in the vault as a new note.

Append a concise query entry to the vault's `log.md`. Never fabricate facts beyond what the vault contains, and never store full chat transcripts.
