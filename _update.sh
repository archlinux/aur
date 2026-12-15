#!/usr/bin/env bash

set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
source ./PKGBUILD

# Futu publishes the filename and byte count in its page data, without a SHA-256.
if ! release=$(curl -fsSL --retry 2 "$url" | jq -Rers '
  split("window.__INITIAL_STATE__=")[1] | split("</script>")[0] | fromjson
  | .download | select(.client == "linux" and .doc.label == "Linux")
  | .doc.version as $version
  | select($version | test("\\A[0-9]+\\.[0-9]+\\.[0-9]+\\z"))
  | [.releaseList[] | select(.label == "Linux" and .isBeta == 0 and .version == $version
      and .fileName == "FTNN_desktop_\($version)_amd64.deb")]
  | select(length == 1) | .[0]
  | select(.filesize | tostring | test("\\A[1-9][0-9]*\\z"))
  | [.version, .fileName, .filesize] | @tsv
'); then
  printf 'No unique stable Linux amd64 release found at %s\n' "$url" >&2
  exit 1
fi
IFS=$'\t' read -r version filename size <<<"$release"

if [[ $(vercmp "$version" "$pkgver") == -1 ]]; then
  printf 'Refusing to downgrade from %s to %s\n' "$pkgver" "$version" >&2
  exit 1
fi
# Do not download the entire deb on every check. Pass --check-rebuild to rehash it.
if [[ $version == "$pkgver" && ${1:-} != --check-rebuild ]]; then
  printf 'Already up to date: %s-%s\n' "$pkgver" "$pkgrel"
  exit 0
fi

tmpdir=$(mktemp -d .update.XXXXXXXX)
trap 'rm -rf -- "$tmpdir"' EXIT
download_url="https://softwaredownload.futunn.com/$filename"
deb="$tmpdir/$filename"
curl -fsSL --retry 2 "$download_url" -o "$deb"
[[ $(stat -c %s "$deb") == "$size" ]] || { echo 'Unexpected deb size.' >&2; exit 1; }
control=$(bsdtar -xOf "$deb" 'control.tar.*' | bsdtar -xOf - ./control)
for field in 'Package: FTNN' 'Architecture: amd64' "Version: $version"; do
  grep -Fqx "$field" <<<"$control" || { printf 'Missing %s\n' "$field" >&2; exit 1; }
done
sha256=$(sha256sum "$deb" | cut -d' ' -f1)

next_pkgrel=1
if [[ $version == "$pkgver" ]]; then
  if [[ $sha256 == "${sha256sums[0]}" ]]; then
    printf 'Already up to date: %s-%s\n' "$pkgver" "$pkgrel"
    exit 0
  fi
  next_pkgrel=$((pkgrel + 1))
fi

# Stage both files and keep the reviewed license and launcher checksums intact.
previous="$pkgname $pkgver-$pkgrel"
sed -E \
  -e "s/^pkgver=.*/pkgver=$version/" \
  -e "s/^pkgrel=.*/pkgrel=$next_pkgrel/" \
  -e "s/^sha256sums=\\('[0-9a-f]{64}'/sha256sums=('$sha256'/" \
  PKGBUILD >"$tmpdir/PKGBUILD"

(
  cd "$tmpdir"
  source ./PKGBUILD
  [[ $pkgver == "$version" && $pkgrel == "$next_pkgrel" &&
     ${source[0]##*::} == "$download_url" && ${sha256sums[0]} == "$sha256" ]] || {
    echo 'Generated PKGBUILD does not match the release.' >&2
    exit 1
  }
  makepkg --printsrcinfo >.SRCINFO
  grep -Fqx $'\tsource = '"${source[0]}" .SRCINFO
  grep -Fqx $'\tsha256sums = '"$sha256" .SRCINFO
)
mv "$tmpdir/PKGBUILD" "$tmpdir/.SRCINFO" .
printf 'Updated %s -> %s-%s\n' "$previous" "$version" "$next_pkgrel"
