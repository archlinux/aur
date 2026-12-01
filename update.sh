#!/bin/bash
# Tracks the Discord Phoenix Linux x64 build that sunbird.tools lists (AppImage +
# SHA-256) and the Sunbird commit its loader (version.json) was built from. Updates
# PKGBUILD/.SRCINFO if either changed, builds to verify, and commits.
# The 395 MB AppImage is only downloaded when its build id changed.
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
latest_loader=$(curl -fsSL https://assets.sunbird.tools/version.json | sed -n 's/.*"loader": *"\([^"]*\)".*/\1/p')

if [[ -z "$latest_build" || -z "$app_sha" || -z "$latest_loader" ]]; then
	echo "Could not read build id / sha256 / loader version from sunbird.tools" >&2
	exit 1
fi

current_build=$(awk -F= '/^_build=/{print $2}' "$pkgbuild")
current_loader=$(awk -F= '/^_loader=/{print $2}' "$pkgbuild")
current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")
current_rel=$(awk -F= '/^pkgrel=/{print $2}' "$pkgbuild")

if [[ "$latest_build" == "$current_build" && "$latest_loader" == "$current_loader" ]]; then
	echo "Already up to date (build $current_build, loader $current_loader)"
	exit 0
fi

workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT

# The loader version ends in the short commit it was built from; resolve it and pin the
# source tarball by commit and checksum.
sunbird_commit=$(curl -fsSL "https://api.github.com/repos/sunbird-tools/sunbird/commits/${latest_loader##*-}" | jq -r '.sha // empty')
if [[ -z "$sunbird_commit" ]]; then
	echo "Could not resolve the Sunbird commit for loader $latest_loader" >&2
	exit 1
fi
curl -fsSL -o "sunbird-$sunbird_commit.tar.gz" "https://github.com/sunbird-tools/sunbird/archive/$sunbird_commit.tar.gz"
loader_sha=$(sha256sum "sunbird-$sunbird_commit.tar.gz" | cut -d' ' -f1)

new_ver=$current_ver
new_rel=$((current_rel + 1))

if [[ "$latest_build" != "$current_build" ]]; then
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
	new_rel=1
	cp "$workdir/p.AppImage" "discord-phoenix-$new_ver.AppImage"
	sed -i "s/^_build=.*/_build=$latest_build/; s/^sha256sums=('[0-9a-f]*'/sha256sums=('$app_sha'/" "$pkgbuild"
else
	echo "Updating loader $current_loader -> $latest_loader"
	curl -fsSL -o "discord-phoenix-$new_ver.AppImage" "https://dl.redeem.saarland/desktop/$current_build/linux-x64.AppImage"
fi

sed -i \
	-e "s/^pkgver=.*/pkgver=$new_ver/" \
	-e "s/^pkgrel=.*/pkgrel=$new_rel/" \
	-e "s/^_loader=.*/_loader=$latest_loader/" \
	-e "s/^_sunbird=.*/_sunbird=$sunbird_commit/" \
	-e "/^sha256sums=/{n;s/'[0-9a-f]*'/'$loader_sha'/}" \
	"$pkgbuild"

makepkg --printsrcinfo >.SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.pkg.tar.* ./*.AppImage ./sunbird-*.tar.gz
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to $new_ver-$new_rel (loader $latest_loader)"

echo "Updated to $new_ver-$new_rel and committed."
