#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

repo="javy-fernandez/datacraft"
api="https://api.github.com/repos/$repo/releases/latest"
latest=$(curl -fsSL "$api" | jq -r '.tag_name // empty')
current=$(sed -n 's/^pkgver=//p' PKGBUILD)

if [[ -z "$latest" ]]; then
  echo "No release found" >&2
  exit 1
fi

latest=${latest#v}

if [[ "$latest" == "$current" ]]; then
  echo "Already at $current"
  exit 0
fi

if [[ "$(printf '%s\n%s\n' "$current" "$latest" | sort -V | tail -n1)" != "$latest" ]]; then
  echo "Latest release $latest is older than $current"
  exit 0
fi

if ! git diff --quiet || ! git diff --cached --quiet; then
  echo "Working tree is dirty; commit or revert changes first" >&2
  exit 1
fi

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

declare -A sums
for arch in x86_64 aarch64; do
  case "$arch" in
    x86_64) asset=x64 ;;
    aarch64) asset=arm64 ;;
  esac
  file="$tmp/DataCraft-$latest-linux-$asset.tar.gz"
  url="https://github.com/$repo/releases/download/v$latest/DataCraft-$latest-linux-$asset.tar.gz"
  echo "Downloading $asset..."
  curl -fsSL -o "$file" "$url"
  sums[$arch]=$(sha256sum "$file" | cut -d' ' -f1)
done

sed -i -E "s/^pkgver=.*/pkgver=$latest/; s/^pkgrel=.*/pkgrel=1/" PKGBUILD
sed -i -E "s/^sha256sums_x86_64=.*/sha256sums_x86_64=('${sums[x86_64]}')/" PKGBUILD
sed -i -E "s/^sha256sums_aarch64=.*/sha256sums_aarch64=('${sums[aarch64]}')/" PKGBUILD

gen_srcinfo() {
  if command -v makepkg >/dev/null 2>&1; then
    makepkg --printsrcinfo > .SRCINFO
    return
  fi

  # fallback
  (
    set +u
    # shellcheck disable=SC1091
    source ./PKGBUILD
    set -u

    emit() {
      local key=$1; shift
      local v
      for v in "$@"; do
        [[ -n $v ]] && printf '\t%s = %s\n' "$key" "$v"
      done
    }

    printf 'pkgbase = %s\n' "$pkgname"
    emit pkgdesc "${pkgdesc:-}"
    emit pkgver "${pkgver:-}"
    emit pkgrel "${pkgrel:-}"
    emit epoch "${epoch:-}"
    emit url "${url:-}"
    emit install "${install:-}"
    emit changelog "${changelog:-}"
    emit arch "${arch[@]}"
    emit groups "${groups[@]}"
    emit license "${license[@]}"
    emit noextract "${noextract[@]}"
    emit options "${options[@]}"
    emit backup "${backup[@]}"
    emit validpgpkeys "${validpgpkeys[@]}"
    emit depends "${depends[@]}"
    emit makedepends "${makedepends[@]}"
    emit checkdepends "${checkdepends[@]}"
    emit optdepends "${optdepends[@]}"
    emit provides "${provides[@]}"
    emit conflicts "${conflicts[@]}"
    emit replaces "${replaces[@]}"
    emit source "${source[@]}"
    emit sha256sums "${sha256sums[@]}"

    for a in "${arch[@]}"; do
      for field in source sha256sums depends makedepends checkdepends optdepends provides conflicts replaces; do
        var="${field}_${a}"
        if declare -p "$var" &>/dev/null; then
          declare -n ref="$var"
          emit "$var" "${ref[@]}"
        fi
      done
    done

    printf '\npkgname = %s\n' "$pkgname"
  ) > .SRCINFO
}

gen_srcinfo

if [[ ! -s .SRCINFO ]]; then
  echo ".SRCINFO is empty or missing; aborting before commit" >&2
  exit 1
fi

if ! grep -q "^	pkgver = $latest$" .SRCINFO; then
  echo "Warning: .SRCINFO pkgver does not match $latest" >&2
  exit 1
fi

git add PKGBUILD .SRCINFO
git commit -m "Update to $latest"
git push origin master

echo "Updated datacraft-bin to $latest"
