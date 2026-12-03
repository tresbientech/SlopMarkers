# Contribute to SlopMarkers

## Change a list

1. Edit the list in `markers/<lang>/<family>.txt`.
2. When an edit changes what the family hits, add a `! Match:` or a `! Clean:`
   line with a sentence that shows it.
3. Run the checks:

   ```sh
   python3 scripts/lint.py
   python3 -m unittest discover -s tests
   ```

4. Send the pull request to `main`.

The section [The format](README.md#the-format) of the README has the rules for
each line.

## Add a family

Copy the header of a list in the same folder, then set `Family`, `Phrasing`,
`Match` and `Clean`. Keep `! Block: false` until a corpus of text written by
people measures at most 1 hit per 10,000 words for the family.

## Add a language

Write one list per family in `markers/<lang>/`, with the ISO 639-1 code of the
language as the folder name. Write the `! Phrasing:` line in the language.

## Import entries from another project

Put the imported entries after your own, and open them with a line
`! Source: name, SPDX id, https URL of the rule file`. The SPDX id is `MIT` or
`BSD-3-Clause`. Add the license text of the project as
`markers/LICENSES/name.txt`.

## Release

A maintainer pushes a date tag, such as `2026.12.03`. The workflow `Lists`
runs the checks, adds the release lines to the header of each list and
publishes the archive.
