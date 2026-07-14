from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[3]
SKILLS_ROOT = ROOT / "skills"
HELPER = SKILLS_ROOT / "project-llm-wiki" / "scripts" / "project_wiki.py"
INIT_SKILL = SKILLS_ROOT / "vault-wiki-init" / "SKILL.md"
TEMPLATES = SKILLS_ROOT / "vault-llm-wiki" / "assets" / "templates" / "vault"

# The maintenance trio init used to hand-inline as `<vault>/skills/vault-*/`
# copies. Post-#2 they are globally installed skills; init must never write
# vault-local copies of them again.
TRIO = ("vault-ingest", "vault-query", "vault-lint")

# Section markers unique to the pre-#7 embedded copies. None may survive: the
# core skill and its assets/templates/vault/ are the single source now.
EMBEDDED_BODY_MARKERS = (
    # Embedded trio skill frontmatter (the drift bug being fixed).
    "name: vault-ingest",
    "name: vault-query",
    "name: vault-lint",
    # Embedded trio protocol bodies.
    "Daily Digest Protocol",
    "## Structural Mode",
    "## Semantic Mode",
    # Embedded control-file template bodies (now single-sourced in the core).
    "# Vault Schema — Claude Operating Instructions",
    "# AI Note-Taking Principles",
    # Embedded wiki-system project notes (Step 8).
    "# Vault LLM Wiki — Overview",
    "# Vault LLM Wiki — Usage Guide",
)


class VaultWikiInitAliasTests(unittest.TestCase):
    def run_helper(self, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(HELPER), *args],
            capture_output=True,
            text=True,
            check=False,
            cwd=cwd,
        )

    def test_init_skill_is_thin_and_references_single_sources(self):
        text = INIT_SKILL.read_text()

        # Trigger frozen: name + the `vault wiki init` phrase still fire it.
        self.assertIn("name: vault-wiki-init", text)
        self.assertIn("vault wiki init", text)

        # Points at the core skill (as a skill, not just a projects/ path) and
        # its single-source templates, and builds the skeleton via the helper.
        self.assertIn("`vault-llm-wiki`", text)
        self.assertIn("assets/templates/vault", text)
        self.assertIn("--profile vault", text)

        # Verifies the global vault skills instead of writing vault-local copies.
        self.assertIn("verify", text.lower())
        for name in TRIO:
            self.assertIn(name, text)

        # Genuinely thin — the old inlined skill was 852 lines.
        self.assertLessEqual(
            len(text.splitlines()),
            150,
            f"vault-wiki-init is not thin ({len(text.splitlines())} lines)",
        )

    def test_init_skill_carries_no_embedded_copies(self):
        text = INIT_SKILL.read_text()
        for marker in EMBEDDED_BODY_MARKERS:
            with self.subTest(marker=marker):
                self.assertNotIn(
                    marker,
                    text,
                    f"vault-wiki-init still embeds a copy: {marker!r}",
                )

    def test_installed_templates_match_verify_dont_install_behavior(self):
        # Step 6 copies these single-source templates verbatim, so their content
        # must not contradict #7's verify-don't-install / no-project-notes change.
        log_template = (TEMPLATES / "log.md").read_text()
        # The bootstrap log must not claim vault-local skill copies were installed.
        self.assertNotIn("Skills installed:", log_template)
        for name in TRIO:
            self.assertNotIn(f"skills/{name}/SKILL.md", log_template)

        claude_template = (TEMPLATES / "CLAUDE.md").read_text()
        # Key Files must not reference the dropped wiki-system project notes.
        self.assertNotIn("projects/vault-llm-wiki/overview.md", claude_template)
        self.assertNotIn("projects/vault-llm-wiki/usage.md", claude_template)

    def test_helper_skeleton_writes_no_in_vault_skill_copies(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            result = self.run_helper("init", "--profile", "vault", "--root", str(root))
            self.assertEqual(0, result.returncode, result.stdout + result.stderr)

            # The skeleton includes a skills/ dir but never seeds trio copies.
            self.assertTrue((root / "skills").is_dir())
            for name in TRIO:
                copy = root / "skills" / name / "SKILL.md"
                self.assertFalse(copy.exists(), f"init wrote a vault-local {copy}")


if __name__ == "__main__":
    unittest.main()
