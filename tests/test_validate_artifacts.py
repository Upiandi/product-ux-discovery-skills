import io
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_artifacts  # noqa: E402

try:
    import yaml
except ImportError:  # pragma: no cover - stdlib fallback
    yaml = None


EXAMPLE_DISCOVERY = REPO_ROOT / "examples" / "coffee-roastery" / "discovery"
SECOND_EXAMPLE_DISCOVERY = REPO_ROOT / "examples" / "warehouse-dispatch-sync" / "discovery"
THIRD_EXAMPLE_DISCOVERY = REPO_ROOT / "examples" / "clinic-intake-billing-sync" / "discovery"
LIBRARY_PATH = REPO_ROOT / "references" / "validated-methods.md"


class TestValidateArtifacts(unittest.TestCase):
    def setUp(self):
        self.tmpdir = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmpdir)

    def copy_example(self):
        dest = self.tmpdir / "discovery"
        shutil.copytree(EXAMPLE_DISCOVERY, dest)
        return dest

    def run_validator(self, folder, extra_args=None):
        argv = [str(folder)] + (extra_args or [])
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = validate_artifacts.main(argv)
        return code, buf.getvalue()

    def test_example_dossier_passes_cleanly(self):
        code, out = self.run_validator(EXAMPLE_DISCOVERY)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_second_example_dossier_passes_cleanly(self):
        code, out = self.run_validator(SECOND_EXAMPLE_DISCOVERY)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_third_example_dossier_passes_cleanly(self):
        code, out = self.run_validator(THIRD_EXAMPLE_DISCOVERY)
        self.assertEqual(code, 0, out)
        self.assertIn("0 error(s), 0 warning(s)", out)

    def test_allow_partial_accepts_single_valid_artifact(self):
        partial = self.tmpdir / "partial"
        partial.mkdir()
        shutil.copy(EXAMPLE_DISCOVERY / "01-problem-framing.md", partial / "01-problem-framing.md")

        strict_code, _ = self.run_validator(partial)
        self.assertEqual(strict_code, 1)

        partial_code, out = self.run_validator(partial, ["--allow-partial"])
        self.assertEqual(partial_code, 0, out)

    def test_invalid_date_format_fails(self):
        dest = self.copy_example()
        p = dest / "01-problem-framing.md"
        p.write_text(p.read_text().replace("created: 2026-12-06", "created: YYYY-MM-DD"))
        code, out = self.run_validator(dest)
        self.assertEqual(code, 1)
        self.assertIn("expected YYYY-MM-DD", out)

    def test_research_label_without_url_fails(self):
        dest = self.copy_example()
        p = dest / "05-ux-gate-report.md"
        p.write_text(p.read_text().replace(" (https://baymard.com/research)", ""))
        code, out = self.run_validator(dest)
        self.assertEqual(code, 1)
        self.assertIn("missing a source URL", out)

    def test_index_stage_status_mismatch_fails(self):
        dest = self.copy_example()
        p = dest / "01-problem-framing.md"
        p.write_text(p.read_text().replace("status: validated", "status: draft", 1))
        code, out = self.run_validator(dest)
        self.assertEqual(code, 1)
        self.assertIn("Stage Status for 01-problem-framing.md", out)

    def test_method_in_frontmatter_missing_from_body_fails(self):
        dest = self.copy_example()
        p = dest / "01-problem-framing.md"
        text = p.read_text().replace("  - Five Whys\n", "  - Five Whys\n  - Service Blueprint\n")
        p.write_text(text)
        code, out = self.run_validator(dest)
        self.assertEqual(code, 1)
        self.assertIn("missing from Methods Used section: Service Blueprint", out)

    def test_missing_gate_verdict_is_error(self):
        dest = self.copy_example()
        p = dest / "05-ux-gate-report.md"
        text = p.read_text().replace("PASS WITH RISKS", "PENDING")
        p.write_text(text)
        code, out = self.run_validator(dest)
        self.assertEqual(code, 1)
        self.assertIn("Verdict section does not state PASS", out)

    def test_missing_edge_case_fails(self):
        dest = self.copy_example()
        p = dest / "04-journey-ia.md"
        text = p.read_text().replace(
            "### Cost, Effort, or Switching Resistance",
            "### Something Else",
        )
        p.write_text(text)
        code, out = self.run_validator(dest)
        self.assertEqual(code, 1)
        self.assertIn("mandatory edge case missing: Cost, Effort, or Switching Resistance", out)

    def test_missing_unchecked_assumptions_section_fails(self):
        dest = self.copy_example()
        p = dest / "01-problem-framing.md"
        text = p.read_text().replace(
            "## Unchecked Assumptions and Smallest Tests",
            "## Something Else",
        )
        p.write_text(text)
        code, out = self.run_validator(dest)
        self.assertEqual(code, 1)
        self.assertIn("required section missing: Unchecked Assumptions and Smallest Tests", out)

    def test_stage_method_references_sync_with_library(self):
        lib_names = validate_artifacts.library_method_names(LIBRARY_PATH)
        self.assertIsNotNone(lib_names)
        stage_files = sorted((REPO_ROOT / "skills").glob("*/references/methods-stage-*.md"))
        self.assertEqual(len(stage_files), 5)
        for sf in stage_files:
            headings = [
                line[3:].strip()
                for line in sf.read_text(encoding="utf-8").splitlines()
                if line.startswith("## ")
            ]
            self.assertTrue(headings, f"No method headings found in {sf}")
            for method in headings:
                self.assertIn(method, lib_names, f"{method!r} in {sf} not in validated-methods.md")

    def test_dossier_rules_synced_across_all_skills(self):
        skill_dirs = sorted(p for p in (REPO_ROOT / "skills").iterdir() if p.is_dir())
        self.assertEqual(len(skill_dirs), 6)
        canonical = (REPO_ROOT / "skills" / "product-ux-discovery" / "references" / "dossier-rules.md").read_text(encoding="utf-8")
        for sd in skill_dirs:
            rules_path = sd / "references" / "dossier-rules.md"
            self.assertTrue(rules_path.exists(), f"Missing dossier-rules.md in {sd.name}")
            self.assertEqual(
                rules_path.read_text(encoding="utf-8"),
                canonical,
                f"dossier-rules.md out of sync in {sd.name}",
            )

    def test_validator_script_synced_in_orchestrator_skill(self):
        root_script = (REPO_ROOT / "scripts" / "validate_artifacts.py").read_text(encoding="utf-8")
        skill_script = REPO_ROOT / "skills" / "product-ux-discovery" / "scripts" / "validate_artifacts.py"
        self.assertTrue(skill_script.exists(), "Missing validate_artifacts.py in skills/product-ux-discovery/scripts/")
        self.assertEqual(
            skill_script.read_text(encoding="utf-8"),
            root_script,
            "skills/product-ux-discovery/scripts/validate_artifacts.py out of sync with scripts/validate_artifacts.py",
        )

    def test_validated_methods_synced_in_orchestrator_skill(self):
        root_lib = LIBRARY_PATH.read_text(encoding="utf-8")
        skill_lib = REPO_ROOT / "skills" / "product-ux-discovery" / "references" / "validated-methods.md"
        self.assertTrue(skill_lib.exists(), "Missing validated-methods.md in skills/product-ux-discovery/references/")
        self.assertEqual(
            skill_lib.read_text(encoding="utf-8"),
            root_lib,
            "skills/product-ux-discovery/references/validated-methods.md out of sync with references/validated-methods.md",
        )

    def test_research_colon_url_and_zero_count_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "discovery"
            shutil.copytree(EXAMPLE_DISCOVERY, d)
            p = d / "05-ux-gate-report.md"
            text = p.read_text(encoding="utf-8")
            text = text.replace("research: 1", "research: 2")
            text += "\nSummary note: 0 [RESEARCH] and 0 [FIELD-EVIDENCE] were missing.\n"
            text += "Extra verified claim [RESEARCH: https://example.com/study]\n"
            p.write_text(text, encoding="utf-8")
            code, out = self.run_validator(d)
            self.assertEqual(code, 0, out)

    def test_skill_host_compatibility_and_budget(self):
        forbidden_tokens = ("${CLAUDE_SESSION_ID}", "${CLAUDE_SKILL_DIR}", "${CLAUDE_PLUGIN_ROOT}", "${CLAUDE_PROJECT_DIR}", "$ARGUMENTS")
        skill_files = sorted((REPO_ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(skill_files), 6)
        for sf in skill_files:
            text = sf.read_text(encoding="utf-8")
            lines = text.splitlines()
            self.assertLess(len(lines), 500, f"{sf} exceeds 500 lines")
            fm_text, _ = validate_artifacts.split_frontmatter(text)
            self.assertIsNotNone(fm_text, f"{sf} missing frontmatter")
            if yaml is not None:
                strict_fm = yaml.safe_load(fm_text)
                self.assertIsInstance(strict_fm, dict, f"invalid YAML mapping in {sf}")
                self.assertEqual(strict_fm.get("name"), sf.parent.name, f"strict YAML name mismatch in {sf}")
                self.assertIsInstance(strict_fm.get("description"), str, f"strict YAML description must be a string in {sf}")
            for line in fm_text.splitlines():
                if line.startswith("description:"):
                    raw_val = line.split(":", 1)[1].strip()
                    if ": " in raw_val:
                        self.assertTrue(
                            (raw_val.startswith('"') and raw_val.endswith('"'))
                            or (raw_val.startswith("'") and raw_val.endswith("'")),
                            f"description containing ': ' must be quoted in {sf}",
                        )
            fm = validate_artifacts.parse_frontmatter(fm_text)
            self.assertEqual(fm.get("name"), sf.parent.name, f"name mismatch in {sf}")
            desc = fm.get("description", "")
            self.assertTrue(desc, f"empty description in {sf}")
            self.assertLessEqual(len(desc.split()), 75, f"description too long in {sf}")
            for tok in forbidden_tokens:
                self.assertNotIn(tok, text, f"Claude-only token {tok} found in {sf}")


if __name__ == "__main__":
    unittest.main()
