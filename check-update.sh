#!/bin/bash
# check-update.sh — query xAI's yum repo for the latest grok-bot RPM.
#
#   ./check-update.sh           print latest version, sha256 and URL
#   ./check-update.sh --apply   also bump pkgver + sha256 in ./PKGBUILD
#
# Requires: curl, python3, gzip (all standard on Arch).
set -euo pipefail

BASE='https://downloads.cursor.com/yumrepo/grok-bot'
HERE="$(cd "$(dirname "$0")" && pwd)"

repomd="$(curl -fsSL "$BASE/repodata/repomd.xml")"
primary_href="$(printf '%s' "$repomd" | python3 -c '
import sys, xml.etree.ElementTree as ET
ns = {"r": "http://linux.duke.edu/metadata/repo"}
root = ET.fromstring(sys.stdin.read())
for d in root.findall("r:data", ns):
    if d.get("type") == "primary":
        print(d.find("r:location", ns).get("href"))
        break
')"
[ -n "$primary_href" ] || { echo "no primary metadata found" >&2; exit 1; }

curl -fsSL "$BASE/$primary_href" | gzip -d | python3 -c '
import sys, xml.etree.ElementTree as ET
ns = {"c": "http://linux.duke.edu/metadata/common"}
root = ET.fromstring(sys.stdin.read())
best = None
for p in root.findall("c:package", ns):
    if p.find("c:arch", ns).text != "x86_64":
        continue
    v = p.find("c:version", ns)
    key = tuple(int(x) for x in v.get("ver").split("."))
    if best is None or key > best[0]:
        best = (key, v.get("ver"),
                p.find("c:checksum", ns).text,
                p.find("c:location", ns).get("href"))
if best is None:
    sys.exit("no x86_64 package in repo")
_, ver, sha, href = best
print(f"latest:  {ver}")
print(f"sha256:  {sha}")
print(f"url:     {href}")
' > "$HERE/.latest"

cat "$HERE/.latest"

if [ "${1:-}" = "--apply" ]; then
  ver="$(awk '/^latest:/ {print $2}' "$HERE/.latest")"
  sha="$(awk '/^sha256:/ {print $2}' "$HERE/.latest")"
  python3 - "$HERE/PKGBUILD" "$ver" "$sha" <<'EOF'
import re, sys
path, ver, sha = sys.argv[1:4]
s = open(path).read()
s = re.sub(r"^pkgver=.*$", f"pkgver={ver}", s, count=1, flags=re.M)
s = re.sub(r"^pkgrel=.*$", "pkgrel=1", s, count=1, flags=re.M)
# replace only the first sha256sums entry (the RPM)
s = re.sub(r"(sha256sums=\(\n  ')[0-9a-f]{64}(')", rf"\g<1>{sha}\g<2>", s, count=1)
open(path, "w").write(s)
EOF
  rm -f "$HERE/.latest"
  echo "PKGBUILD bumped to $ver — review, then: makepkg -si"
else
  rm -f "$HERE/.latest"
fi