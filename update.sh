#!/bin/bash
# Bump PKGBUILD to the newest client in Amazon's signed apt repository.
set -euo pipefail
cd "$(dirname "$0")"

repo=https://d3nt0h4h6pmmc4.cloudfront.net/ubuntu/dists/noble
key_url=https://workspaces-client-linux-public-key.s3-us-west-2.amazonaws.com/ADB332E7.asc
key_fpr=A6BF651A1797E7C4A825CA2FBEB35010ADB332E7

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export GNUPGHOME="$tmp/gnupg"
mkdir -m 700 "$GNUPGHOME"

curl -fsS "$key_url" -o "$tmp/key.asc"
curl -fsS "$repo/InRelease" -o "$tmp/InRelease"
curl -fsS "$repo/main/binary-amd64/Packages" -o "$tmp/Packages"

# InRelease must be signed by the pinned key; read only the signed text
gpg --quiet --import "$tmp/key.asc"
gpg --quiet --status-file "$tmp/status" --output "$tmp/Release" --decrypt "$tmp/InRelease"
grep -q "^\[GNUPG:\] VALIDSIG .* $key_fpr\$" "$tmp/status"

# Release (signed) -> Packages -> deb
sum=$(awk '/^SHA256:/ {s=1; next} /^[^ ]/ {s=0} s && $3 == "main/binary-amd64/Packages" {print $1}' "$tmp/Release")
echo "$sum  $tmp/Packages" | sha256sum --check --quiet

read -r version sha256 < <(
  awk '/^Version:/ {v=$2} /^SHA256:/ {print v, $2}' "$tmp/Packages" | sort -V | tail -n 1
)
[[ $version =~ ^[0-9.]+-[0-9]+$ && $sha256 =~ ^[0-9a-f]{64}$ ]]

if grep -q "$sha256" PKGBUILD; then
  echo "Already up to date: $version"
  exit
fi

sed -i \
  -e "s/^pkgver=.*/pkgver=${version%-*}/" \
  -e "s/^_debrel=.*/_debrel=${version#*-}/" \
  -e "s/^pkgrel=.*/pkgrel=1/" \
  -e "s/^sha256sums=.*/sha256sums=('$sha256')/" \
  PKGBUILD
makepkg --printsrcinfo > .SRCINFO
echo "Updated to $version"
