# SlopMarkers

SlopMarkers has word lists of the phrasing that marks text written by a
language model, one list per family and language. The lists use the syntax of
the filter lists of ad blockers: header lines that start with `!`, plain
entries, `/regex/` lines and `@@` exceptions. [skinsuit](https://github.com/tresbientech/skinsuit) reads them in
its hook and in its checker.

## Layout

- `markers/<lang>/<family>.txt`: one family in one language. The folder name is
  the ISO 639-1 code of the language, such as `en` or `fr`.
- `markers/LICENSES/<source>.txt`: the license text of each imported source.
- `scripts/build.sh`: writes the release tree of a version.
- `scripts/check.sh`: runs the checks of skinsuit on the lists.

## A list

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

- `Phrasing` is the fix that a writer reads on a hit.
- `Match` has a text that the family must hit, and `Clean` has a text that it
  must pass. The checks test both.
- With `Block: true`, a host can stop a reply on a hit. A family blocks only when
  the corpus of skinsuit measures at most 1 hit per 10,000 words.
- `! Source:` credits the entries after it. Each list of this repo opens its
  own entries with `! Source: slopmarkers`. An import has the line
  `! Source: name, SPDX id, https URL of the rule file`, and its license text
  is in `markers/LICENSES/name.txt`.
- The release fills `%version%` and `%timestamp%`.

The skinsuit README has the full rules for entries, in its section
[Marker lists](https://github.com/tresbientech/skinsuit#marker-lists).

## Use the lists

Each release has an archive, `slopmarkers-<version>.tar.gz`, with the folder
`markers/`. The versions are dates: `2026.12.03`, then `2026.12.03.1` for a
second release on the same day.

skinsuit ships a copy of one release. To load a list of your own next to it,
see the setting `markers` in the skinsuit README.

## Contribute

Report a false positive or a missing marker with the issue forms. The
[guide for contributors](CONTRIBUTING.md) has the steps for a pull request.

## License

GPL-3.0. See `LICENSE`. An imported entry has the license of its source, in
`markers/LICENSES/`.
