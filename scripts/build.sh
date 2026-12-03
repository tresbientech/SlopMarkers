#!/bin/sh
# build.sh VERSION OUT: writes the release tree of VERSION into OUT. The lists get VERSION and the time in their
# header, and LICENSE becomes markers/LICENSES/slopmarkers.txt, the file of the credit `! Source: slopmarkers`.
set -eu
version=$1
out=$2
root=$(cd "$(dirname "$0")/.." && pwd)
stamp=$(LC_ALL=C date -u '+%d %b %Y %H:%M UTC')
mkdir -p "$out"
cp -R "$root/markers" "$out/"
cp "$root/LICENSE" "$out/markers/LICENSES/slopmarkers.txt"
for list in "$out"/markers/*/*.txt; do
  sed -i "s/%version%/$version/; s/%timestamp%/$stamp/" "$list"
done
