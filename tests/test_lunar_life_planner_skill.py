from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "lunar-life-planner"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class LunarLifePlannerSkillTests(unittest.TestCase):
    def test_skill_defaults_to_html_visual_card_output(self):
        skill_md = read(SKILL / "SKILL.md")

        self.assertIn("single-file HTML visual card", skill_md)
        self.assertIn("Default to creating an `.html` file", skill_md)
        self.assertIn("Markdown-only output is secondary", skill_md)

    def test_html_card_reference_is_linked_from_skill(self):
        skill_md = read(SKILL / "SKILL.md")

        self.assertIn("references/html-card-guidelines.md", skill_md)

    def test_output_templates_include_screenshot_friendly_html_card(self):
        templates = read(SKILL / "references" / "output-templates.md")

        self.assertIn("<!doctype html>", templates.lower())
        self.assertIn(".planner-card", templates)
        self.assertIn("1080px", templates)
        self.assertIn("1350px", templates)

    def test_html_card_guidelines_define_visual_constraints(self):
        guidelines = read(SKILL / "references" / "html-card-guidelines.md")

        self.assertIn("single-file HTML", guidelines)
        self.assertIn("screenshot", guidelines)
        self.assertIn("No external assets", guidelines)

if __name__ == "__main__":
    unittest.main()
