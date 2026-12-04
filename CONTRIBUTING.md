# Contribute to SlopMarkers

A pull request goes to `main`. I review every change by hand, so keep one
change of a list per pull request. [FORMAT.md](FORMAT.md) has the rules for
each line.

Run the checks before you push:

```sh
python3 scripts/lint.py
python3 -m unittest discover -s tests
```

## Change a list

Edit `markers/<lang>/<family>.txt`. When the edit changes what the family hits,
add a `! Match:` or a `! Clean:` line with a sentence that shows it. A new
entry for a false positive is usually an `@@` exception, not a removal.

## Add a tell

Copy the header of a list in the same folder. Then write the seven keys of
the family: `Family`, `Description`, `Phrasing`, `Group`, `Group phrasing`,
`Match` and `Clean`. Keep `! Block: false` until a corpus of text written by
people measures at most 1 hit per 10,000 words for the family.

For the `Group`, pick the group in the [README](README.md#the-groups) with the
fix that fits the tell. Then copy the `Group phrasing` line from a list of that
group in the same folder. When the folder has no list of that group yet, write
the fix of the group in the language of the folder.

For a tell that fits none of the groups, add a group: its id in `GROUPS` of
`scripts/lint.py`, and its row in the table of the README.

## Add a language

Write one list per family in `markers/<lang>/`, with the ISO 639-1 code of the
language as the folder name. Write the `Description` and `Phrasing` lines in
that language. A language can start with a few families.

A list has the `Group` of its family in the other languages. Write the
`Group phrasing` of a group once in the new language, and copy that line to
every list of the group.

## Bring your list

Put your entries after the entries written for SlopMarkers, and open them with
a line `! Source: name, SPDX id, https URL of the rule file`. Add the license
text of your project as `markers/LICENSES/name.txt`. The license must be one
that GPL-3.0 can include: `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`,
`Apache-2.0`, `CC0-1.0` or `GPL-3.0-or-later`.

An entry that another list already has stays in one place only, so remove the
duplicates from your part.

## Release

I push a date tag, such as `2026.12.03`. The workflow `Lists` runs the checks,
adds the release lines to the header of each list and publishes the archive.
