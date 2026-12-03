# SlopMarkers

Lists of phrases from AI slop, one per family and language.
The lists use the syntax of adblock lists (`!` headers, plain entries, `/regex/`
lines and `@@` exceptions), so any tool can reuse them.
[skinsuit](https://github.com/tresbientech/skinsuit) uses them to flag slop in
its hook and its checker.

## Layout

- `markers/<lang>/<family>.txt`: one family in one language. The folder name is
  the ISO 639-1 code of the language, such as `en` or `fr`.
- `markers/LICENSES/<source>.txt`: the license text of each imported source.
- `scripts/lint.py`: checks the syntax of the lists, with the standard library
  of Python only.
- `scripts/build.sh`: writes the release tree of a version.

## The format

A list is a UTF-8 text file with one family. It starts with header lines, then
has one entry per line:

```
! Family: banned-vocab
! Phrasing: Name the concrete thing instead.
! Block: false
! Match: A robust cache.
! Clean: A stable cache.
! Homepage: https://github.com/tresbientech/SlopMarkers
! License: https://github.com/tresbientech/SlopMarkers/blob/main/LICENSE
! Issues: https://github.com/tresbientech/SlopMarkers/issues
! Version: %version%
! Last modified: %timestamp%
! Source: slopmarkers
robust
seamless*
/(?i)\bdelve\b/
@@robust statistics
```

- The keys of a family are `Family`, `Phrasing`, `Block`, `Match` and `Clean`.
  `Family` is the file name without `.txt`. `Family` and `Phrasing` appear
  once, and `Match` and `Clean` appear one or more times.
- `Phrasing` is the fix that a writer reads on a hit.
- A `Match` line has a text that the family must hit, and a `Clean` line has a
  text that it must pass.
- `Block` is `true` or `false`, and `false` is the default. Set `true` only
  when a corpus of text written by people measures at most 1 hit per 10,000
  words for the family. A tool may stop a text on a hit of such a family.
- The keys of the release are `Homepage`, `License`, `Issues`, `Version` and
  `Last modified`, once each. The release fills `%version%` and `%timestamp%`.
- A list has no `! Lang:` line, because its folder is its language. A tool that
  loads a list from another place sets its language itself.
- A line that starts with `!` after the first entry is a comment, and so is a
  `!` line with another key. Blank lines are skipped.
- A line `! Source: name, SPDX id, https URL of the rule file` credits the
  entries after it, up to the next `! Source:` line. The id is `BSD-3-Clause`
  or `MIT`, and the license text of the project is in
  `markers/LICENSES/name.txt`. The line `! Source: slopmarkers` opens the
  entries written for SlopMarkers itself. In a list with a `! Source:` line,
  each entry comes after one.
- A line between two slashes, such as `/(?i)\bfoo\b/`, is a Python regular
  expression. It gets no flag.
- A reader normalizes the text and the entries before it matches: NFKC, `’` to
  `'` and `ß` to `ss`. Write a `/regex/` line against the normalized text, with
  `'`.
- Any other line is a plain entry. Case does not matter, and a blank matches
  any run of white space, line breaks included. The edges of an entry follow
  its first and last characters. A letter of a script with spaces gets a word
  edge. A character of Chinese, Japanese, Thai, Lao, Khmer or Myanmar matches
  inside a word.
- A `*` in a plain entry stands for letters and combining marks. A leading `*`
  matches from the start of the word.
- An entry hits at every start that it matches, so that two entries that
  overlap both hit.
- A line that starts with `@@` is an exception. The rest of the line is a
  plain entry or a `/regex/`. A hit is dropped when one match of an exception
  contains it. With `@@deep dive into the heap`, the entry `deep dive` stays
  silent in that phrase and still hits in `a deep dive into the code`.
  Exceptions apply to every loaded list, whatever its language and its action,
  so a list of a user can silence an entry of these lists. A list of only `@@`
  lines still needs the full header.

`scripts/lint.py` checks the header, the credit lines and the entries. A reader
of the lists tests the `Match` and `Clean` lines with its own matcher: skinsuit
runs them at each release that it takes.

## Use the lists

Each release has an archive, `slopmarkers-<version>.tar.gz`, with the folder
`markers/`. The versions are dates: `2026.12.03`, then `2026.12.03.1` for a
second release on the same day.

## Contribute

Report a false positive or a missing marker with the issue forms. The
[guide for contributors](CONTRIBUTING.md) has the steps for a pull request.

## License

GPL-3.0-or-later. You can redistribute the lists and modify them under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later
version. See `LICENSE`. An imported entry has the license of its source, in
`markers/LICENSES/`.
