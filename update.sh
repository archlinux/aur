#!/bin/bash
# Reads the Linux x64 build and SHA-256 that sunbird.tools lists for Discord
# Phoenix, updates PKGBUILD/.SRCINFO if the build changed, and commits.
# Only downloads the AppImage (~400 MB) when the build id changed.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

pkgbuild="PKGBUILD"

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
	echo "Working tree not clean, aborting" >&2
	exit 1
fi

page=$(curl -fsSL https://sunbird.tools/)
latest_build=$(grep -oE 'dl\.redeem\.saarland/desktop/[0-9a-z]+/linux-x64\.AppImage' <<<"$page" | head -1 | cut -d/ -f3)
app_sha=$(grep -oE 'linux-x64\.AppImage.{0,1500}' <<<"$page" | grep -oE '\b[0-9a-f]{64}\b' | head -1)

if [[ -z "$latest_build" || -z "$app_sha" ]]; then
	echo "Could not read build id / sha256 from sunbird.tools" >&2
	exit 1
fi

current_build=$(awk -F= '/^_build=/{print $2}' "$pkgbuild")

if [[ "$latest_build" == "$current_build" ]]; then
	echo "Already up to date (build $current_build)"
	exit 0
fi

workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT

echo "Updating build $current_build -> $latest_build"
curl -fsSL -o "$workdir/p.AppImage" "https://dl.redeem.saarland/desktop/$latest_build/linux-x64.AppImage"
actual=$(sha256sum "$workdir/p.AppImage" | cut -d' ' -f1)
if [[ "$actual" != "$app_sha" ]]; then
	echo "SHA-256 mismatch: site says $app_sha, got $actual" >&2
	exit 1
fi

# Read the version from the embedded .desktop without running the AppImage:
# the squashfs starts right after the runtime's ELF section headers.
offset=$(python3 -I -c '
import struct, sys
h = open(sys.argv[1], "rb").read(64)
shoff = struct.unpack_from("<Q", h, 0x28)[0]
shentsize, shnum = struct.unpack_from("<HH", h, 0x3a)
print(shoff + shentsize * shnum)' "$workdir/p.AppImage")
tail -c +"$((offset + 1))" "$workdir/p.AppImage" >"$workdir/sq.img"
7z x -y -o"$workdir/ex" "$workdir/sq.img" '*.desktop' >/dev/null
new_ver=$(sed -n 's/^X-AppImage-Version=//p' "$workdir"/ex/*.desktop | head -1)
if [[ -z "$new_ver" ]]; then
	echo "Could not read X-AppImage-Version" >&2
	exit 1
fi

cp "$workdir/p.AppImage" "discord-phoenix-$new_ver.AppImage"
sed -i \
	-e "s/^pkgver=.*/pkgver=$new_ver/" \
	-e "s/^pkgrel=.*/pkgrel=1/" \
	-e "s/^_build=.*/_build=$latest_build/" \
	-e "s/^sha256sums=('[0-9a-f]*'/sha256sums=('$app_sha'/" \
	"$pkgbuild"

makepkg --printsrcinfo >.SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.pkg.tar.* ./*.AppImage
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to $new_ver"

echo "Updated to $new_ver and committed."
