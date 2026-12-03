# Contribute to SlopMarkers

## Change a list

1. Edit the list in `markers/<lang>/<family>.txt`.
2. When an edit changes what the family hits, add a `! Match:` or a `! Clean:`
   line with a sentence that shows it.
3. Run the checks: `scripts/check.sh`. It clones skinsuit at the head of `dev`,
   puts the lists in place of its own copy and runs the tests, the static checks
   and the corpus. It needs `git` and `python3`.
4. Send the pull request to `main`.

## Add a family

Copy the header of a list in the same folder, then set `Family`, `Phrasing`,
`Match` and `Clean`. Keep `! Block: false` until the corpus of skinsuit
measures at most 1 hit per 10,000 words for the family.

## Add a language

A language needs a stopword file and a corpus in skinsuit, and its lists here:

1. Add the stopword file and the corpus files with a pull request to skinsuit.
   The section "Add a language" of the skinsuit README has the steps.
2. Write one list per family in `markers/<lang>/`, with the `! Phrasing:` line
   in the language.

## Import entries from another project

Open the imported entries with a line
`! Source: name, SPDX id, https URL of the rule file`. The SPDX id is `MIT` or
`BSD-3-Clause`. Add the license text of the project as
`markers/LICENSES/name.txt`.

## Release

A maintainer pushes a date tag, such as `2026.12.03`. The workflow `Release`
runs the checks, fills the header of each list and publishes the archive.
