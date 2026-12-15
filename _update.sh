#!/usr/bin/env bash

set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
source ./PKGBUILD

# Use the exact tag from the app's manifest. GitHub's /releases/latest can lag.
if ! release=$(curl -fsSL --retry 2 "$url/releases/latest/download/latest.json" |
  jq -er '
    .version as $v
    | select($v | test("\\A[0-9]+\\.[0-9]+\\.[0-9]+\\z"))
    | .platforms["linux-x86_64"].url
    | select(. == "https://github.com/github/app/releases/download/v\($v)/GitHub-Copilot-linux-x64.AppImage")
    | [$v, .] | @tsv
  '); then
  echo 'Invalid Linux x86_64 release manifest.' >&2
  exit 1
fi
IFS=$'\t' read -r version download_url <<<"$release"

if [[ $(vercmp "$version" "$pkgver") == -1 ]]; then
  printf 'Refusing to downgrade from %s to %s\n' "$pkgver" "$version" >&2
  exit 1
fi
if ! sha256=$(curl -fsSL --retry 2 "https://api.github.com/repos/github/app/releases/tags/v$version" |
  jq -er --arg tag "v$version" --arg url "$download_url" '
    select(.tag_name == $tag and .draft == false and .prerelease == false)
    | [.assets[] | select(.browser_download_url == $url)]
    | select(length == 1) | .[0].digest
    | select(test("\\Asha256:[0-9a-f]{64}\\z")) | ltrimstr("sha256:")
  '); then
  printf 'Missing or ambiguous SHA-256 for %s\n' "$download_url" >&2
  exit 1
fi

tmpdir=$(mktemp -d .update.XXXXXXXX)
trap 'rm -rf -- "$tmpdir"' EXIT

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
  curl -fsSL --retry 2 "${source[1]##*::}" -o "$_license"
  if ! printf '%s  %s\n' "${sha256sums[1]}" "$_license" | sha256sum --check --status; then
    echo 'Upstream License.md changed. Review it before updating the checksum.' >&2
    exit 1
  fi
  makepkg --printsrcinfo >.SRCINFO
  grep -Fqx $'\tsource = '"${source[0]}" .SRCINFO
  grep -Fqx $'\tsha256sums = '"$sha256" .SRCINFO
)
mv "$tmpdir/PKGBUILD" "$tmpdir/.SRCINFO" .
printf 'Updated %s -> %s-%s\n' "$previous" "$version" "$next_pkgrel"
