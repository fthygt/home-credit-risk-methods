"""Check relative links and keep the public example self-contained."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_links(self):
        competition = "https://www.kaggle.com/competitions/home-credit-default-risk"
        external = set()
        for path in [ROOT / "README.md", *(ROOT / "docs").glob("*.md")]:
            body = path.read_text(encoding="utf-8")
            self.assertEqual(body.count("```") % 2, 0)
            for link in re.findall(r"\]\(([^)\n]+)\)", body):
                if link.startswith("https://"):
                    external.add(link)
                else:
                    target = (path.parent / link).resolve()
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), link)
        self.assertEqual(external, {competition, competition + "/rules", competition + "/data"})
