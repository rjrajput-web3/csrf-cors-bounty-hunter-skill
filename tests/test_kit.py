"""Self-tests: structure of the skill kit (stdlib unittest)."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class KitTests(unittest.TestCase):
    def test_readme_and_skill_exist(self):
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "SKILL.md").exists())
        self.assertTrue((ROOT / "LICENSE").exists())

    def test_five_patterns(self):
        self.assertEqual(len(list((ROOT / "patterns").glob("*.md"))), 5)

    def test_pattern_sections(self):
        for p in sorted((ROOT / "patterns").glob("*.md")):
            t = p.read_text(encoding="utf-8")
            for s in ("## Root cause", "## Detection", "## Proof sketch",
                      "## Fix", "## Audit checklist"):
                self.assertIn(s, t, f"{p.name} missing {s}")

    def test_checklist_and_templates(self):
        self.assertTrue((ROOT / "checklists/CSRF-CORS-AUDIT-CHECKLIST.md").exists())
        self.assertTrue((ROOT / "templates/ORIGIN-MAP.md").exists())
        self.assertTrue((ROOT / "templates/REPORT-TEMPLATE.md").exists())

    def test_no_personal_info(self):
        for p in ROOT.rglob("*.md"):
            t = p.read_text(encoding="utf-8").lower()
            self.assertNotIn("xyzcryp0", t)
            self.assertNotIn("@gmail", t)

    def test_readme_links_exist(self):
        t = (ROOT / "README.md").read_text(encoding="utf-8")
        for rel in ("SKILL.md", "templates/ORIGIN-MAP.md",
                    "checklists/CSRF-CORS-AUDIT-CHECKLIST.md",
                    "templates/REPORT-TEMPLATE.md", "LICENSE"):
            self.assertIn(rel, t)
            self.assertTrue((ROOT / rel).exists())


if __name__ == "__main__":
    unittest.main()
