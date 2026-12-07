"""Consistency checks for the cleeng-integration-review skill and its evaluation fixtures.

The skill has no scripts. Its fixtures are run by hand in an agent (tests/fixtures/integrations/README.md);
these tests keep the rule index, the reference files and EXPECTED.json in step.
"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "skills" / "cleeng-integration-review" / "references"
FIXTURES = ROOT / "tests" / "fixtures" / "integrations"


def index_rules() -> dict[str, str]:
    text = (REFERENCES / "rules-index.md").read_text(encoding="utf-8")
    return dict(re.findall(r"^\| ([A-Z]+-\d{2}) \|.*\| `([a-z-]+\.md)` \|$", text, re.M))


class IntegrationReviewTest(unittest.TestCase):
    def test_rule_index_matches_rule_sections(self):
        sections = {
            rule: path.name
            for path in REFERENCES.glob("*.md")
            for rule in re.findall(r"^## ([A-Z]+-\d{2}) ", path.read_text(encoding="utf-8"), re.M)
        }
        self.assertEqual(index_rules(), sections)

    def test_expected_findings_point_at_real_lines(self):
        expected = json.loads((FIXTURES / "EXPECTED.json").read_text(encoding="utf-8"))
        rules = index_rules()
        self.assertEqual(set(expected), {p.name for p in FIXTURES.iterdir() if p.is_dir()})
        for fixture, findings in expected.items():
            for item in findings:
                self.assertIn(item["rule"], rules, f"{fixture}: unknown rule {item['rule']}")
                lines = (FIXTURES / fixture / item["file"]).read_text(encoding="utf-8").splitlines()
                where = f"{fixture}: {item['file']}:{item['line']}"
                self.assertTrue(1 <= item["line"] <= len(lines), f"{where} is outside the file")
                self.assertTrue(lines[item["line"] - 1].strip(), f"{where} is blank")


class OpenApiIndexTest(unittest.TestCase):
    def test_endpoint_index_line_ranges_point_at_operations(self):
        openapi = REFERENCES / "openapi"
        index = (openapi / "endpoints.md").read_text(encoding="utf-8")
        for section in re.split(r"^## ", index, flags=re.M)[1:]:
            filename = re.search(r"`references/openapi/([\w.-]+\.json)`", section).group(1)
            text = (openapi / filename).read_text(encoding="utf-8")
            lines = text.splitlines()
            spec = json.loads(text)
            rows = re.findall(r"^\| (\w+) \| `([^`]+)` \| .* \| (\d+)-(\d+) \| ", section, re.M)
            self.assertEqual(len(rows), sum(len(ops) for ops in spec["paths"].values()), filename)
            for method, path, first, last in rows:
                operation = spec["paths"][path][method.lower()]
                block = "\n".join(lines[int(first) - 1 : int(last)]).rstrip(",")
                self.assertEqual(json.loads("{" + block + "}"), {method.lower(): operation}, f"{method} {path}")


if __name__ == "__main__":
    unittest.main()
