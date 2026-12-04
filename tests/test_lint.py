import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import lint  # noqa: E402

HEADER = """! Family: x
! Description: A tell.
! Phrasing: Fix it.
! Group: vague-claims
! Group phrasing: Name it.
! Match: a
! Clean: b
"""
IMPORT = "! Source: acme, MIT, https://example.org/a.yml\n"


class LintTest(unittest.TestCase):
    def lint(self, body, license_name=None, header=HEADER):
        with tempfile.TemporaryDirectory() as tmp:
            folder = pathlib.Path(tmp)
            (folder / "LICENSES").mkdir()
            (folder / "en").mkdir()
            path = folder / "en" / "x.txt"
            path.write_text(header + body, encoding="utf-8")
            if license_name:
                (folder / "LICENSES" / f"{license_name}.txt").write_text("license", encoding="utf-8")
            return lint.problems(path, folder)

    def test_a_full_header_passes(self):
        self.assertEqual(self.lint("! Block: true\nfoo\n/(?i)\\bbar\\b/\n@@foo bar\n"), [])

    def test_a_missing_key_fails(self):
        for key in ("Family", "Description", "Phrasing", "Group", "Group phrasing", "Match", "Clean"):
            with self.subTest(key=key):
                header = "".join(line + "\n" for line in HEADER.splitlines() if not line.startswith(f"! {key}:"))
                self.assertIn(f"en/x.txt: {key} must appear", self.lint("foo\n", header=header)[-1])

    def test_a_key_twice_fails_except_match_and_clean(self):
        self.assertEqual(self.lint("! Match: c\n! Clean: d\nfoo\n"), [])
        self.assertIn("en/x.txt: Phrasing must appear once in the header", self.lint("! Phrasing: Again.\nfoo\n"))

    def test_a_key_line_after_an_entry_is_a_comment(self):
        self.assertEqual(self.lint("foo\n! Phrasing: Again.\n! Block: maybe\n"), [])

    def test_the_family_names_the_file(self):
        self.assertIn("en/x.txt line 1: Family is 'y', and the file is x.txt", self.lint("foo\n", header=HEADER.replace("Family: x", "Family: y")))

    def test_bad_values_fail(self):
        self.assertEqual(len(self.lint("! Block: yes\nfoo\n")), 1)
        self.assertEqual(len(self.lint("foo\n", header=HEADER.replace("Fix it.", ""))), 1)

    def test_an_unknown_group_fails(self):
        self.assertIn("en/x.txt line 4: Group must be one of", self.lint("foo\n", header=HEADER.replace("vague-claims", "stock-word"))[0])

    def test_a_lang_line_fails(self):
        self.assertEqual(len(self.lint("! Lang: en\nfoo\n")), 1)

    def test_bad_entries_fail(self):
        for entry in ("/(/", "/a*/", "@@/(/", "*", "@@**"):
            with self.subTest(entry=entry):
                self.assertEqual(len(self.lint(entry + "\n")), 1)

    def test_own_entries_above_an_import_pass(self):
        self.assertEqual(self.lint("foo\n" + IMPORT + "bar\n", "acme"), [])

    def test_list_without_source_lines_passes(self):
        self.assertEqual(self.lint("foo\n"), [])

    def test_source_line_without_a_field_fails(self):
        problems = self.lint("foo\n! Source: acme, MIT\nbar\n", "acme")
        self.assertEqual(len(problems), 1)
        self.assertIn("en/x.txt line 9", problems[0])

    def test_the_own_credit_is_no_source(self):
        self.assertIn("en/x.txt line 8", self.lint("! Source: slopmarkers\nfoo\n")[0])

    def test_a_license_outside_gpl_3_fails(self):
        self.assertIn("GPL-2.0-only", self.lint("! Source: acme, GPL-2.0-only, https://example.org/a.yml\nbar\n", "acme")[0])

    def test_a_license_that_gpl_3_includes_passes(self):
        self.assertEqual(self.lint("! Source: acme, Apache-2.0, https://example.org/a.yml\nbar\n", "acme"), [])

    def test_url_without_https_fails(self):
        self.assertEqual(len(self.lint("! Source: acme, MIT, http://example.org/a.yml\nbar\n", "acme")), 1)

    def test_missing_license_file_fails(self):
        self.assertIn("LICENSES/acme.txt", self.lint(IMPORT + "bar\n")[0])

    def test_empty_section_fails(self):
        self.assertIn("en/x.txt line 9", self.lint("foo\n" + IMPORT, "acme")[0])

    def test_misspelled_source_line_fails(self):
        for line in ("!Source: acme", "! Source acme", "! source: acme", "! SOURCE : acme"):
            with self.subTest(line=line):
                self.assertIn("en/x.txt line 9", self.lint(f"foo\n{line}\nbar\n")[0])

    def test_source_name_with_a_path_fails(self):
        self.assertEqual(len(self.lint("! Source: ../acme, MIT, https://example.org/a.yml\nbar\n", "../acme")), 1)


if __name__ == "__main__":
    unittest.main()
