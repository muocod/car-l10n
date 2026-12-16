import contextlib
import io
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import l10n

RES = ROOT / "tests" / "sample" / "res"


class L10nTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.table = self.dir / "strings.csv"
        quiet = contextlib.redirect_stdout(io.StringIO())
        quiet.__enter__()
        self.addCleanup(quiet.__exit__, None, None, None)

    def save(self, rows):
        l10n.write_csv(self.table, ["name", "ru", "uz"], rows)

    def test_extract_uses_glossary_and_skips_non_translatable(self):
        l10n.extract(RES, self.table, ROOT / "glossary.csv")
        rows = {r["name"]: r for r in l10n.read_csv(self.table)}
        self.assertEqual(set(rows), {"title_settings", "title_language", "battery_level", "open_trunk"})
        self.assertEqual(rows["title_settings"]["ru"], "Настройки")

    def test_lost_placeholder_is_an_error(self):
        self.save([{"name": "battery_level", "ru": "Заряд", "uz": "Quvvat %1$d%%"}])
        errors, _ = l10n.problems(RES, self.table)
        self.assertEqual(len(errors), 1)
        self.assertIn("ru placeholders", errors[0])

    def test_unknown_and_unsafe_names_are_errors(self):
        self.save([{"name": "gone", "ru": "a", "uz": "a"}, {"name": 'x"><y', "ru": "a", "uz": "a"}])
        errors, _ = l10n.problems(RES, self.table)
        self.assertEqual(len(errors), 2)

    def test_build_escapes_apostrophes(self):
        self.save([{"name": "open_trunk", "ru": "Открыть багажник", "uz": "Yo'l & <yukxona>"}])
        l10n.build(RES, self.table, self.dir / "out")
        node = ET.parse(self.dir / "out" / "res" / "values-uz" / "strings.xml").getroot()[0]
        self.assertEqual(node.text, "Yo\\'l & <yukxona>")


if __name__ == "__main__":
    unittest.main()
