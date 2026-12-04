# The format of a list

A list is a UTF-8 text file in `markers/<lang>/<family>.txt`, with one family
in one language. The folder name is the ISO 639-1 code of the language, such
as `en` or `fr`. A list starts with header lines, then has one entry per line:

```
! Family: banned-vocab
! Description: Words that models write far more often than people do.
! Phrasing: Name the concrete thing instead.
! Group: stock-words
! Group phrasing: Name the concrete thing.
! Block: false
! Match: A robust cache.
! Clean: A stable cache.
robust
seamless*
/(?i)\bdelve\b/
@@robust statistics
! Source: acme, MIT, https://example.org/acme/vocab.yml
synergy
```

## The header

- The keys of a family are `Family`, `Description`, `Phrasing`, `Group`,
  `Group phrasing`, `Block`, `Match` and `Clean`. The first five appear once.
  `Match` and `Clean` appear one or more times.
- `Family` is the file name without `.txt`.
- `Description` defines the tell, in the language of the list.
- `Phrasing` is the fix for the writer, in the language of the list.
- `Group` is the id of the group of the family. The [README](README.md#the-groups)
  has the table of the eight groups. A family has the same group in every
  language.
- `Group phrasing` is the fix of the group, in the language of the list. All
  the lists of a group in one folder have the same line. A tool can print it
  once for the hits of several families.
- A `Match` line has a text that the family must hit, and a `Clean` line has a
  text that it must pass.
- `Block` is `true` or `false`, and `false` is the default. `true` marks a
  family with at most 1 hit per 10,000 words in a corpus of text written by
  people.
- A list has no `! Lang:` line, because its folder is its language. A tool that
  loads a list from another place sets its language itself.
- A release adds five lines after the keys of the family: `Homepage`,
  `License`, `Issues`, `Version` and `Last modified`. The lists in the repo
  have none of them.

## The entries

- Any line that does not start with `!` or `@@` is a plain entry. Case does
  not matter, and a blank matches any run of white space, line breaks
  included.
- The edges of a plain entry follow its first and last characters. A letter of
  a script with spaces gets a word edge. A character of Chinese, Japanese,
  Thai, Lao, Khmer or Myanmar matches inside a word.
- A `*` in a plain entry stands for letters and combining marks. A leading `*`
  matches from the start of the word.
- A line between two slashes, such as `/(?i)\bfoo\b/`, is a Python regular
  expression. It gets no flag.
- A reader normalizes the text and the entries before it matches: NFKC, `’` to
  `'` and `ß` to `ss`. Write a `/regex/` line against the normalized text, with
  `'`.
- An entry hits at every start that it matches, so that two entries that
  overlap both hit.
- A line that starts with `@@` is an exception. The rest of the line is a
  plain entry or a `/regex/`. A hit is dropped when one match of an exception
  contains it. With `@@deep dive into the heap`, the entry `deep dive` stays
  silent in that phrase and still hits in `a deep dive into the code`.
- An exception applies to every list that a reader loads, in every language,
  so that a list of your own can silence an entry of these lists. A list of
  only `@@` lines still needs the full header.
- A line that starts with `!` after the first entry is a comment, and so is a
  `!` line with another key. Blank lines are skipped.

## Credits

The entries above the first `! Source:` line are written for SlopMarkers. A
line `! Source: name, SPDX id, https URL of the rule file` credits the entries
after it to another project, up to the next `! Source:` line. The license text
of the project is in `markers/LICENSES/name.txt`.

The SPDX id is one of the licenses that a GPL-3.0-or-later work can include:
`MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `Apache-2.0`, `CC0-1.0` or
`GPL-3.0-or-later`.

## Checks

`scripts/lint.py` checks the header, the credit lines and the entries. It also
compares the lists: one `Group phrasing` per group and language, and one
`Group` per family. A reader
tests the `Match` and `Clean` lines with its own matcher.
