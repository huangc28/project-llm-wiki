from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]
SKILLS_ROOT = ROOT / "skills"
CORE = "vault-llm-wiki"

# The maintenance trio (ticket #6): each becomes a thin alias to the vault core,
# with its frontmatter name/description frozen so triggers stay identical.
ALIASES = (
    (
        "vault-ingest",
        "`vault-ingest` mode",
        "Ingest a raw source into the Obsidian vault wiki. Use when the user "
        "wants to ingest or process a bookmark, URL, file, or source into "
        "existing vault notes with compounding updates.",
    ),
    (
        "vault-query",
        "`vault-query` mode",
        "Answer questions by synthesizing knowledge from the Obsidian vault "
        "wiki. Use when the user asks what they know about a topic, wants a "
        "synthesis, or wants connections across notes.",
    ),
    (
        "vault-lint",
        "`vault-lint` mode",
        "Health check the Obsidian vault wiki. Use when the user wants a vault "
        "lint, structural health check, semantic contradiction scan, or vault "
        "hygiene report.",
    ),
)

# Section markers that only appear in the pre-#6 full-protocol copies. A thin
# alias must not restate any of them — the core owns the protocol body now.
RESTATED_PROTOCOL_MARKERS = {
    "vault-ingest": ("Daily Digest Protocol", "Source Summary Page"),
    "vault-query": ("## Protocol", "## Quality Check"),
    "vault-lint": (
        "Structural Mode (Deterministic)",
        "Semantic Mode (LLM Reasoning)",
        "Reindex Mode",
    ),
}


class VaultModeAliasTests(unittest.TestCase):
    def alias_text(self, alias):
        return (SKILLS_ROOT / alias / "SKILL.md").read_text()

    def test_trio_are_thin_aliases_pointing_at_the_core(self):
        for alias, mode_phrase, description in ALIASES:
            with self.subTest(alias=alias):
                text = self.alias_text(alias)
                # Frontmatter name + description frozen (triggers unchanged).
                self.assertIn(f"name: {alias}", text)
                self.assertIn(description, text)
                # Points at the shared core, and names its mode.
                self.assertIn("Thin alias", text)
                self.assertIn(CORE, text)
                self.assertIn(mode_phrase, text)

    def test_trio_do_not_restate_the_protocol_body(self):
        for alias in RESTATED_PROTOCOL_MARKERS:
            with self.subTest(alias=alias):
                text = self.alias_text(alias)
                # No restated section headers from the old full copies.
                for marker in RESTATED_PROTOCOL_MARKERS[alias]:
                    self.assertNotIn(
                        marker,
                        text,
                        f"{alias} restates protocol body: {marker!r}",
                    )
                # No restated format/log/output fenced blocks — those live in
                # the core. Thin aliases carry none (like project-wiki-*).
                self.assertNotIn("```", text, f"{alias} carries a fenced block")
                # Genuinely thin: full copies were 45-122 lines; the core-backed
                # aliases stay well under that.
                self.assertLessEqual(
                    len(text.splitlines()),
                    32,
                    f"{alias} is not thin ({len(text.splitlines())} lines)",
                )

    def test_lint_alias_backs_structural_pass_with_helper_and_keeps_semantic_in_core(self):
        text = self.alias_text("vault-lint")
        # Structural pass runs through the vault-profile helper.
        self.assertIn("lint --profile vault", text)
        # Semantic contradiction scan still comes from the core.
        self.assertIn("semantic", text.lower())


if __name__ == "__main__":
    unittest.main()
