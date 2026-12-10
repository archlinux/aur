#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
exec 9<.
flock -x 9

repo=https://download.proxmox.com/debian/pbs-client
index_dir=dists/trixie/test/binary-amd64

# Select the newest exact package match. The index also lists static builds.
latest=$(curl -fsSL "$repo/$index_dir/Packages.gz" | gzip -dc |
    awk -v RS='' -F '\n' '
        /(^|\n)Package: proxmox-backup-client\n/ {
            version = filename = sha256 = ""
            for (i = 1; i <= NF; i++) {
                if ($i ~ /^Version: /) version = substr($i, 10)
                if ($i ~ /^Filename: /) filename = substr($i, 11)
                if ($i ~ /^SHA256: /) sha256 = substr($i, 9)
            }
            print version, filename, sha256
        }
    ' | LC_ALL=C sort -k1,1V | tail -n 1)
read -r version filename sha256 <<< "$latest"
if [[ ! $version =~ ^[0-9]+(\.[0-9]+)+-[0-9]+$ ||
      $filename != "$index_dir/proxmox-backup-client_${version}_amd64.deb" ||
      ! $sha256 =~ ^[[:xdigit:]]{64}$ ]]; then
    printf 'Could not find a valid proxmox-backup-client entry in the Proxmox package index.\n' >&2
    exit 1
fi

pkgver=${version/-/_}
current=$(sed -n 's/^pkgver=//p' PKGBUILD)
if [[ $(vercmp "$pkgver" "$current") != 1 ]]; then
    printf 'Local version %s is up to date (upstream %s).\n' "$current" "$pkgver"
    exit 0
fi

workdir=$(mktemp -d .update.XXXXXXXX)
trap 'rm -rf -- "$workdir"' EXIT

url="$repo/$filename"
archive="$workdir/${filename##*/}"
curl -fsSL "$url" -o "$archive"
printf '%s  %s\n' "$sha256" "$archive" | sha256sum --check --status
sha512=$(sha512sum "$archive")
sha512=${sha512%% *}

sed -e "s|^pkgver=.*|pkgver=$pkgver|" \
    -e 's|^pkgrel=.*|pkgrel=1|' \
    -e "s|^source_x86_64=.*|source_x86_64=(\"$url\")|" \
    -e "s|^sha512sums_x86_64=.*|sha512sums_x86_64=('$sha512')|" \
    PKGBUILD > "$workdir/PKGBUILD"
makepkg -D "$workdir" --printsrcinfo > "$workdir/.SRCINFO"

mv -- "$workdir/PKGBUILD" PKGBUILD
mv -- "$workdir/.SRCINFO" .SRCINFO
printf 'Updated proxmox-backup-client-bin from %s to %s.\n' "$current" "$pkgver"
