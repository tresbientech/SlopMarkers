import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import lint  # noqa: E402

HEADER = """! Family: x
! Phrasing: Fix it.
! Match: a
! Clean: b
! Homepage: https://example.org
! License: https://example.org/LICENSE
! Issues: https://example.org/issues
! Version: %version%
! Last modified: %timestamp%
"""


class LintTest(unittest.TestCase):
    def lint(self, text, license_name=None):
        with tempfile.TemporaryDirectory() as tmp:
            folder = pathlib.Path(tmp)
            (folder / "LICENSES").mkdir()
            (folder / "en").mkdir()
            path = folder / "en" / "x.txt"
            path.write_text(text, encoding="utf-8")
            if license_name:
                (folder / "LICENSES" / f"{license_name}.txt").write_text("license", encoding="utf-8")
            return lint.problems(path, folder)

    def sources(self, body, license_name=None):
        return self.lint(HEADER + body, license_name)

    def test_the_shipped_lists_pass(self):
        self.assertEqual(lint.main(), 0)

    def test_a_full_header_passes(self):
        self.assertEqual(self.lint(HEADER + "! Block: true\nfoo\n/(?i)\\bbar\\b/\n@@foo bar\n"), [])

    def test_a_missing_key_fails(self):
        for key in ("Family", "Phrasing", "Match", "Clean", "Homepage", "License", "Issues", "Version", "Last modified"):
            with self.subTest(key=key):
                text = "".join(line + "\n" for line in HEADER.splitlines() if not line.startswith(f"! {key}:"))
                problems = self.lint(text + "foo\n")
                self.assertTrue(any(f"{key} must appear" in p for p in problems), problems)

    def test_a_key_twice_fails_except_match_and_clean(self):
        self.assertEqual(self.lint(HEADER + "! Match: c\n! Clean: d\nfoo\n"), [])
        self.assertIn("en/x.txt: Phrasing must appear once in the header", self.lint(HEADER + "! Phrasing: Again.\nfoo\n"))

    def test_a_key_line_after_an_entry_is_a_comment(self):
        self.assertEqual(self.lint(HEADER + "foo\n! Phrasing: Again.\n! Block: maybe\n"), [])

    def test_the_family_names_the_file(self):
        self.assertIn("en/x.txt line 1: Family is 'y', and the file is x.txt", self.lint(HEADER.replace("Family: x", "Family: y")))

    def test_bad_values_fail(self):
        self.assertEqual(len(self.lint(HEADER + "! Block: yes\nfoo\n")), 1)
        self.assertEqual(len(self.lint(HEADER.replace("%version%", "2026.12.03") + "foo\n")), 1)
        self.assertEqual(len(self.lint(HEADER.replace("Fix it.", "") + "foo\n")), 1)

    def test_a_lang_line_fails(self):
        self.assertEqual(len(self.lint(HEADER + "! Lang: en\nfoo\n")), 1)

    def test_bad_entries_fail(self):
        for entry in ("/(/", "/a*/", "@@/(/", "*", "@@**"):
            with self.subTest(entry=entry):
                self.assertEqual(len(self.lint(HEADER + entry + "\n")), 1)

    def test_source_lines_with_a_license_file_pass(self):
        self.assertEqual(self.sources("! Source: slopmarkers\nfoo\n! Source: acme, MIT, https://example.org/a.yml\nbar\n", "acme"), [])

    def test_source_line_without_a_field_fails(self):
        problems = self.sources("! Source: slopmarkers\nfoo\n! Source: acme, MIT\nbar\n", "acme")
        self.assertEqual(len(problems), 1)
        self.assertIn("en/x.txt line 12", problems[0])

    def test_unknown_spdx_id_fails(self):
        problems = self.sources("! Source: acme, GPL-3.0, https://example.org/a.yml\nbar\n", "acme")
        self.assertIn("GPL-3.0", problems[0])

    def test_url_without_https_fails(self):
        self.assertEqual(len(self.sources("! Source: acme, MIT, http://example.org/a.yml\nbar\n", "acme")), 1)

    def test_missing_license_file_fails(self):
        problems = self.sources("! Source: acme, MIT, https://example.org/a.yml\nbar\n")
        self.assertIn("LICENSES/acme.txt", problems[0])

    def test_entry_above_the_first_source_line_fails(self):
        problems = self.sources("foo\n! Source: slopmarkers\nbar\n")
        self.assertIn("en/x.txt line 10", problems[0])

    def test_empty_section_fails(self):
        problems = self.sources("! Source: slopmarkers\nfoo\n! Source: acme, MIT, https://example.org/a.yml\n", "acme")
        self.assertIn("en/x.txt line 12", problems[0])

    def test_misspelled_source_line_fails(self):
        for line in ("!Source: acme", "! Source acme", "! source: acme", "! SOURCE : acme"):
            with self.subTest(line=line):
                problems = self.sources(f"! Source: slopmarkers\nfoo\n{line}\nbar\n")
                self.assertIn("en/x.txt line 12", problems[0])

    def test_source_name_with_a_path_fails(self):
        self.assertEqual(len(self.sources("! Source: ../acme, MIT, https://example.org/a.yml\nbar\n", "../acme")), 1)

    def test_list_without_source_lines_passes(self):
        self.assertEqual(self.sources("foo\n"), [])


if __name__ == "__main__":
    unittest.main()
