import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


class DocsTest(unittest.TestCase):
    def test_relative_links_resolve(self):
        missing = []
        for path in ROOT.rglob("*.md"):
            if any(part in {".git", ".venv", "archive"} for part in path.parts):
                continue
            text = path.read_text()
            for target in LINK.findall(text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                file_part = target.split("#", 1)[0]
                if not file_part:
                    continue
                resolved = (path.parent / file_part).resolve()
                if not resolved.exists():
                    missing.append(f"{path.relative_to(ROOT)} -> {target}")
        self.assertEqual(missing, [])

    def test_term_list_is_the_source_the_checker_reads(self):
        text = (ROOT / "terms" / "term-list-data-governance.md").read_text()
        bullets = re.findall(r"^- .+$", text, re.M)
        self.assertEqual(len(bullets), len(set(bullets)))
        self.assertEqual(len(bullets), 119)


if __name__ == "__main__":
    unittest.main()
