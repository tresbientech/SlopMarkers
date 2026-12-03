"""Check the syntax of the marker lists. Standard library only.

lint.py   print one line per problem, as `path line N: problem`, and exit 1 when there is one
"""

import pathlib
import re
import sys

MARKERS = pathlib.Path(__file__).resolve().parent.parent / "markers"
# The keys of a family, then the keys of the release, with the placeholder that the release fills.
FAMILY = ("Family", "Phrasing", "Block", "Match", "Clean")
RELEASE = {"Homepage": None, "License": None, "Issues": None, "Version": "%version%", "Last modified": "%timestamp%"}
SPDX_IDS = ("BSD-3-Clause", "MIT")


def source_problems(line, where, folder):
    """The problems of one `! Source:` line."""
    fields = [f.strip() for f in line.partition(":")[2].split(",")]
    if fields == ["slopmarkers"]:
        return []
    if len(fields) != 3:
        return [f"{where}: a source is `slopmarkers` or `name, SPDX id, URL`"]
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
    """The problems of the list at path, in the folder of the lists."""
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    sourced = any(re.match(r"!\s*source\b", line, re.I) for line in lines)
    found, counts, sections, opened, entered = [], {}, {}, None, False
    for number, line in enumerate(lines, 1):
        where = f"{path.relative_to(folder)} line {number}"
        key, _, value = line[1:].partition(":")
        key, value = key.strip(), value.strip()
        if re.match(r"!\s*source\b", line, re.I):
            if not line.startswith("! Source:"):
                found.append(f"{where}: write a source line as `! Source: ...`")
                continue
            opened = number
            sections[opened] = 0
            found += source_problems(line, where, folder)
        elif line.startswith("!") and key == "Lang":
            found.append(f"{where}: a list has no Lang line, because its folder is its language")
        elif line.startswith("!") and not entered and key in (*FAMILY, *RELEASE):
            counts[key] = counts.get(key, 0) + 1
            if not value:
                found.append(f"{where}: {key} is empty")
            elif key == "Family" and value != path.stem:
                found.append(f"{where}: Family is {value!r}, and the file is {path.name}")
            elif key == "Block" and value not in ("true", "false"):
                found.append(f"{where}: Block must be true or false")
            elif RELEASE.get(key) and value != RELEASE[key]:
                found.append(f"{where}: {key} must be {RELEASE[key]}")
        elif line and not line.startswith("!"):
            entered = True
            if sourced and opened is None:
                found.append(f"{where}: an entry comes before the first `! Source:` line")
                break
            if opened is not None:
                sections[opened] += 1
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
    for key in (*FAMILY, *RELEASE):
        many = key in ("Match", "Clean")
        if counts.get(key, 0) == 0 and key != "Block" or counts.get(key, 0) > 1 and not many:
            found.append(f"{path.relative_to(folder)}: {key} must appear {'one or more times' if many else 'once'} in the header")
    return found


def main():
    lists = [path for folder in sorted(MARKERS.iterdir()) if folder.name != "LICENSES" for path in sorted(folder.glob("*.txt"))]
    found = [problem for path in lists for problem in problems(path, MARKERS)]
    print("\n".join(found) or f"{len(lists)} lists pass")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
