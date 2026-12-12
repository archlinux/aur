#!/usr/bin/env bash
# Point the PKGBUILD at a screenie release (default: the latest) and regenerate .SRCINFO.
#   ./update.sh [vX.Y.Z] [--commit]
set -euo pipefail
cd "$(dirname "$0")"

ref=latest commit=
for arg; do
  case $arg in
    --commit) commit=1 ;;
    v[0-9]*) ref=tags/$arg ;;
    *) echo "Usage: $0 [vX.Y.Z] [--commit]" >&2; exit 2 ;;
  esac
done

# Older gh release view versions omit the asset digests.
release=$(gh api "repos/johnpyp/screenie/releases/$ref")
pkgver=$(jq -r '.tag_name | ltrimstr("v")' <<<"$release")
if [[ ! $pkgver =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || ! jq -e '(.draft or .prerelease) | not' <<<"$release" >/dev/null; then
  echo "Expected a published stable release, got v$pkgver" >&2
  exit 1
fi

# Stage both files so a missing asset or a failed makepkg leaves them intact.
tmp=$(mktemp -d)
trap 'rm -r -- "$tmp"' EXIT
cp PKGBUILD "$tmp/"
if [[ $(sed -n 's/^pkgver=//p' PKGBUILD) != "$pkgver" ]]; then
  sed -i "s/^pkgver=.*/pkgver=$pkgver/; s/^pkgrel=.*/pkgrel=1/" "$tmp/PKGBUILD"
fi
for arch in x86_64 aarch64; do
  sum=$(jq -r --arg name "screenie-$pkgver-$arch-unknown-linux-gnu.tar.gz" \
    '.assets[] | select(.name == $name) | .digest // "" | ltrimstr("sha256:")' <<<"$release")
  [[ $sum =~ ^[0-9a-f]{64}$ ]] || { echo "no sha256 for $arch in v$pkgver" >&2; exit 1; }
  sed -i "s/^sha256sums_$arch=.*/sha256sums_$arch=('$sum')/" "$tmp/PKGBUILD"
done
makepkg --dir "$tmp" --printsrcinfo >"$tmp/.SRCINFO"
cp "$tmp/PKGBUILD" "$tmp/.SRCINFO" .

git --no-pager diff --stat HEAD -- PKGBUILD .SRCINFO
version="$pkgver-$(sed -n 's/^pkgrel=//p' PKGBUILD)"
if [[ $commit ]] && ! git diff --quiet HEAD -- PKGBUILD .SRCINFO; then
  git commit -q -m "screenie-bin $version" -- PKGBUILD .SRCINFO
  echo "committed screenie-bin $version"
else
  echo "screenie-bin $version"
fi
