#!/bin/bash
# Reads the Linux x64 Discord Phoenix build that Sunbird recommends (version, package
# URL on Discord's own host, SHA-256) from update.sunbird.tools, updates PKGBUILD/.SRCINFO
# if it changed, builds to verify (makepkg downloads and checks the package), and commits.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

pkgbuild="PKGBUILD"

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
	echo "Working tree not clean, aborting" >&2
	exit 1
fi

pin=$(curl -fsSL https://update.sunbird.tools/discord.json | tr -d '\n' | sed -n 's/.*"linux-x86_64": *{\([^}]*\)}.*/\1/p')
# The entry nests a "previous" build; only the current one is wanted.
pin=${pin%%'"previous"'*}
field() { sed -n "s/.*\"$1\": *\"\{0,1\}\([^\", }]*\).*/\1/p" <<<"$pin"; }
new_ver=$(field version)
url=$(field url)
sha=$(field sha256)
distro=$(sed -n 's#^.*/linux/x64/\([^/]*\)/full\.distro$#\1#p' <<<"$url")
channel=$(sed -n 's#^https://\([a-z]*\)\.dl2\.discordapp\.net/distro/phoenix/\1/linux/x64/.*#\1#p' <<<"$url")

if [[ ! "$new_ver" =~ ^[0-9.]+$ || ! "$sha" =~ ^[0-9a-f]{64}$ || -z "$distro" ]] ||
	[[ -z "$channel" || "$url" != "https://$channel.dl2.discordapp.net/distro/phoenix/$channel/linux/x64/$distro/full.distro" ]]; then
	echo "Could not read a valid linux-x86_64 build from update.sunbird.tools (version='$new_ver' url='$url')" >&2
	exit 1
fi

current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")
current_distro=$(awk -F= '/^_distro=/{print $2}' "$pkgbuild")
current_channel=$(awk -F= '/^_channel=/{print $2}' "$pkgbuild")

if [[ "$new_ver" == "$current_ver" && "$distro" == "$current_distro" && "$channel" == "$current_channel" ]]; then
	echo "Already up to date ($current_ver, package $current_distro)"
	exit 0
fi

echo "Updating $current_ver ($current_distro) -> $new_ver ($distro)"
sed -i \
	-e "s/^pkgver=.*/pkgver=$new_ver/" \
	-e "s/^pkgrel=.*/pkgrel=1/" \
	-e "s/^_distro=.*/_distro=$distro/" \
	-e "s/^_channel=.*/_channel=$channel/" \
	-e "s/^sha256sums=('[0-9a-f]*'/sha256sums=('$sha'/" \
	"$pkgbuild"

makepkg --printsrcinfo >.SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.distro
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to $new_ver"

echo "Updated to $new_ver and committed."

# Exit code 10 tells check-and-push-aur.sh that a new version was built and committed
# (0 = already up to date, anything else = error). The built package is left in place for it to install.
exit 10
