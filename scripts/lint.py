"""Check the syntax of the marker lists. Standard library only.

lint.py   print one line per problem, as `path line N: problem`, and exit 1 when there is one
"""

import pathlib
import re
import sys

MARKERS = pathlib.Path(__file__).resolve().parent.parent / "markers"
KEYS = ("Family", "Description", "Phrasing", "Group", "Group phrasing", "Block", "Match", "Clean")
GROUPS = ("stock-words", "inflated-claims", "vague-claims", "false-contrast", "staged-emphasis", "tail-comment", "chat-residue", "surface-marks")
# The licenses that a GPL-3.0-or-later work can include.
SPDX_IDS = ("Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "CC0-1.0", "GPL-3.0-or-later", "ISC", "MIT")


def source_problems(line, where, folder):
    """The problems of one `! Source: name, SPDX id, URL` line."""
    fields = [f.strip() for f in line.partition(":")[2].split(",")]
    if len(fields) != 3:
        return [f"{where}: a source is `name, SPDX id, URL`"]
    name, spdx, url = fields
    problems = []
    if not re.fullmatch(r"[a-z0-9-]+", name):
        problems.append(f"{where}: a source name has only a-z, 0-9 and -")
    elif not (folder / "LICENSES" / f"{name}.txt").is_file():
        problems.append(f"{where}: LICENSES/{name}.txt is missing")
    if spdx not in SPDX_IDS:
        problems.append(f"{where}: {spdx!r} is not one of {', '.join(SPDX_IDS)}")
    if not re.fullmatch(r"https://\S+", url):
        problems.append(f"{where}: the URL must start with https://")
    return problems


def problems(path, folder):
    """The problems of the list at path, in the folder of the lists, and the first value of each key of its header."""
    found, counts, header, sections, entered = [], {}, {}, {}, False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        where = f"{path.relative_to(folder)} line {number}"
        key, _, value = line[1:].partition(":")
        key, value = key.strip(), value.strip()
        if re.match(r"!\s*source\b", line, re.I):
            if line.startswith("! Source:"):
                sections[number] = 0
                found += source_problems(line, where, folder)
            else:
                found.append(f"{where}: write a source line as `! Source: ...`")
        elif line.startswith("!") and key == "Lang":
            found.append(f"{where}: a list has no Lang line, because its folder is its language")
        elif line.startswith("!") and not entered and key in KEYS:
            counts[key] = counts.get(key, 0) + 1
            header.setdefault(key, value)
            if not value:
                found.append(f"{where}: {key} is empty")
            elif key == "Family" and value != path.stem:
                found.append(f"{where}: Family is {value!r}, and the file is {path.name}")
            elif key == "Group" and value not in GROUPS:
                found.append(f"{where}: Group must be one of {', '.join(GROUPS)}")
            elif key == "Block" and value not in ("true", "false"):
                found.append(f"{where}: Block must be true or false")
        elif line and not line.startswith("!"):
            entered = True
            if sections:
                sections[max(sections)] += 1
            entry = line[2:].strip() if line.startswith("@@") else line
            if len(entry) > 1 and entry[0] == entry[-1] == "/":
                try:
                    if re.compile(entry[1:-1]).fullmatch(""):
                        found.append(f"{where}: the regex matches the empty string")
                except re.error as e:
                    found.append(f"{where}: the regex does not compile: {e}")
            elif not entry.strip("*"):
                found.append(f"{where}: the entry matches the empty string")
    found += [f"{path.relative_to(folder)} line {number}: the section has no entry" for number, count in sections.items() if not count]
    for key in KEYS:
        many = key in ("Match", "Clean")
        if counts.get(key, 0) == 0 and key != "Block" or counts.get(key, 0) > 1 and not many:
            found.append(f"{path.relative_to(folder)}: {key} must appear {'one or more times' if many else 'once'} in the header")
    return found, header


def group_problems(headers):
    """The problems between lists: a group has one phrasing per language, and a family has one group.

    headers has one pair per list: its path from the folder of the lists, and the header that problems() returns."""
    found, phrasings, groups = [], {}, {}
    for where, header in headers:
        # A contributor writes a list, so a key can be missing or empty. problems() reports that list.
        if not all(header.get(key) for key in ("Family", "Group", "Group phrasing")):
            continue
        group, phrasing = header["Group"], header["Group phrasing"]
        first, sentence = phrasings.setdefault((where.parts[0], group), (where, phrasing))
        if sentence != phrasing:
            found.append(f"{where}: Group phrasing differs from {first}")
        first, other = groups.setdefault(header["Family"], (where, group))
        if other != group:
            found.append(f"{where}: Group is {group!r}, and {first} has {other!r}")
    return found


def main():
    lists = [path for folder in sorted(MARKERS.iterdir()) if folder.name != "LICENSES" for path in sorted(folder.glob("*.txt"))]
    found, headers = [], []
    for path in lists:
        list_problems, header = problems(path, MARKERS)
        found += list_problems
        headers.append((path.relative_to(MARKERS), header))
    found += group_problems(headers)
    print("\n".join(found) or f"{len(lists)} lists pass")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
