#!/usr/bin/env bash
# Sync this AUR package with the latest Horizon Atlas GitHub release.
#   ./update.sh          update PKGBUILD/.SRCINFO and commit locally
#   ./update.sh --push   ... and push the commit to the AUR
set -euo pipefail
cd "$(dirname "$0")"

push=0
[[ ${1:-} == --push ]] && push=1

tag=$(curl -fsSL https://api.github.com/repos/nezbut/horizon-atlas/releases/latest |
  jq -r 'select(.draft == false and .prerelease == false) | .tag_name')
[[ $tag == launcher@* ]] || { echo "latest release is not a launcher tag: $tag" >&2; exit 1; }
version=${tag#launcher@}
current=$(sed -n 's/^pkgver=//p' PKGBUILD)

if [[ $version == "$current" ]]; then
  echo "already at $version"
  exit 0
fi

echo "updating $current -> $version"
sed -i "s/^pkgver=.*/pkgver=$version/" PKGBUILD
sums=$(makepkg -g)
SUMS=$sums perl -0777 -i -pe 's/sha256sums=\(.*?\)/$ENV{SUMS}/s' PKGBUILD
makepkg --printsrcinfo > .SRCINFO

git add PKGBUILD .SRCINFO
git commit -m "upgpkg: $version"
if (( push )); then
  git push origin master
fi
