#!/bin/sh
# Runs the checks of skinsuit on these lists. A clone of skinsuit at the head of dev gets the release tree in place
# of its own copy. The Digest of skinsuit has the Phrasing lines of the lists, so the run writes it again first.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git clone -q --depth 1 --branch dev https://github.com/tresbientech/skinsuit "$work/skinsuit"
"$root/scripts/build.sh" 0.0.0 "$work/tree"
rm -rf "$work/skinsuit/skills/skinsuit/scripts/markers"
cp -R "$work/tree/markers" "$work/skinsuit/skills/skinsuit/scripts/markers"
cd "$work/skinsuit"
python3 scripts/compile_digest.py
python3 -m unittest discover -s tests
python3 evals/run.py static
python3 evals/run.py corpus
