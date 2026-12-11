#!/usr/bin/env bash
# Bump the PKGBUILD to the latest upstream GitHub release of nicksenap/grove.
#
# Usage: ./update.sh [--build] [--push] [--force]
#   (none)   update PKGBUILD + .SRCINFO if a newer release exists
#   --build  also test-build the package with makepkg
#   --push   also build, commit and push to the AUR (implies --build)
#   --force  rewrite even if already at the latest version
#
# Set GITHUB_TOKEN to avoid GitHub's anonymous API rate limit.
set -euo pipefail

repo='nicksenap/grove'
cd "$(dirname "$(readlink -f "$0")")"

build=0 push=0 force=0
for arg in "$@"; do
  case "$arg" in
    --build) build=1 ;;
    --push)  build=1 push=1 ;;
    --force) force=1 ;;
    -h|--help) sed -n '2,11p' "$0"; exit 0 ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

for cmd in curl jq makepkg; do
  command -v "$cmd" >/dev/null || { echo "missing dependency: $cmd" >&2; exit 1; }
done

auth=()
[[ -n "${GITHUB_TOKEN:-}" ]] && auth=(-H "Authorization: Bearer $GITHUB_TOKEN")

# /releases/latest skips drafts and pre-releases
tag=$(curl -fsSL "${auth[@]}" "https://api.github.com/repos/$repo/releases/latest" | jq -r '.tag_name')
[[ -n "$tag" && "$tag" != null ]] || { echo "could not read latest release tag" >&2; exit 1; }
new=${tag#v}
cur=$(sed -n 's/^pkgver=//p' PKGBUILD)

if [[ "$new" == "$cur" && $force -eq 0 ]]; then
  echo "Already at latest version $cur"
  exit 0
fi
if [[ $force -eq 0 ]] && [[ "$(vercmp "$new" "$cur")" -lt 0 ]]; then
  echo "Latest upstream release $new is older than packaged $cur, refusing" >&2
  exit 1
fi

echo "Updating $cur -> $new"

# Checksums come from the release's own checksums.txt (no need to download both tarballs)
sums=$(curl -fsSL "https://github.com/$repo/releases/download/$tag/checksums.txt")
sum_for() {
  local s
  s=$(awk -v f="gw_${new}_linux_$1.tar.gz" '$2 == f { print $1 }' <<<"$sums")
  [[ "$s" =~ ^[0-9a-f]{64}$ ]] || { echo "no checksum for linux_$1 in checksums.txt" >&2; exit 1; }
  echo "$s"
}
sha_amd64=$(sum_for amd64)
sha_arm64=$(sum_for arm64)

# pkgrel goes back to 1 on a new upstream version
if [[ "$new" != "$cur" ]]; then
  sed -i 's/^pkgrel=.*/pkgrel=1/' PKGBUILD
fi
sed -i \
  -e "s/^pkgver=.*/pkgver=$new/" \
  -e "s/^sha256sums_x86_64=.*/sha256sums_x86_64=('$sha_amd64')/" \
  -e "s/^sha256sums_aarch64=.*/sha256sums_aarch64=('$sha_arm64')/" \
  PKGBUILD

makepkg --printsrcinfo > .SRCINFO

if [[ $build -eq 1 ]]; then
  makepkg --force --cleanbuild --clean
  command -v namcap >/dev/null && namcap PKGBUILD ./*.pkg.tar.* || true
fi

if [[ $push -eq 1 ]]; then
  git add PKGBUILD .SRCINFO
  git commit -m "Update to $new"
  git push origin HEAD:master
  echo "Pushed grove-worktree-bin $new to the AUR"
fi

echo "Done: PKGBUILD and .SRCINFO are at $new"
