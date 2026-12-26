#!/bin/bash
# Tracks the Linux x64 Discord Phoenix build Sunbird recommends (update.sunbird.tools:
# version, package URL on Discord's own host, SHA-256) and the Sunbird commit its loader
# (version.json) was built from, and its prebuilt loader. Updates PKGBUILD/.SRCINFO if either changed, builds to
# verify (makepkg downloads and checks the package), and commits.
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
latest_ver=$(field version)
url=$(field url)
app_sha=$(field sha256)
latest_distro=$(sed -n 's#^.*/linux/x64/\([^/]*\)/full\.distro$#\1#p' <<<"$url")
channel=$(sed -n 's#^https://\([a-z]*\)\.dl2\.discordapp\.net/distro/phoenix/\1/linux/x64/.*#\1#p' <<<"$url")
if [[ ! "$latest_ver" =~ ^[0-9.]+$ || ! "$app_sha" =~ ^[0-9a-f]{64}$ || -z "$latest_distro" ]] ||
	[[ -z "$channel" || "$url" != "https://$channel.dl2.discordapp.net/distro/phoenix/$channel/linux/x64/$latest_distro/full.distro" ]]; then
	echo "Could not read a valid linux-x86_64 build from update.sunbird.tools (version='$latest_ver' url='$url')" >&2
	exit 1
fi
manifest=$(curl -fsSL https://assets.sunbird.tools/version.json)
latest_loader=$(sed -n 's/.*"loader": *"\([^"]*\)".*/\1/p' <<<"$manifest")

if [[ -z "$latest_loader" ]]; then
	echo "Could not read loader version from sunbird.tools" >&2
	exit 1
fi

current_distro=$(awk -F= '/^_distro=/{print $2}' "$pkgbuild")
current_channel=$(awk -F= '/^_channel=/{print $2}' "$pkgbuild")
current_loader=$(awk -F= '/^_loader=/{print $2}' "$pkgbuild")
current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")
current_rel=$(awk -F= '/^pkgrel=/{print $2}' "$pkgbuild")

if [[ "$latest_ver" == "$current_ver" && "$latest_distro" == "$current_distro" && "$channel" == "$current_channel" && "$latest_loader" == "$current_loader" ]]; then
	echo "Already up to date ($current_ver, package $current_distro, loader $current_loader)"
	exit 0
fi

# The loader version ends in the short commit it was built from; resolve it, and pin the
# prebuilt loader (checked against the CRC32 Sunbird publishes) and its LICENSE by checksum.
sunbird_commit=$(curl -fsSL "https://api.github.com/repos/sunbird-tools/sunbird/commits/${latest_loader##*-}" | jq -r '.sha // empty')
if [[ -z "$sunbird_commit" ]]; then
	echo "Could not resolve the Sunbird commit for loader $latest_loader" >&2
	exit 1
fi
workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT
curl -fsSL -o "$workdir/libphoenix.so" https://assets.sunbird.tools/plugins/libphoenix-linux-x86_64.so
curl -fsSL -o "$workdir/LICENSE" "https://raw.githubusercontent.com/sunbird-tools/sunbird/$sunbird_commit/LICENSE"
want_crc=$(sed -n 's/.*"libphoenix-linux-x86_64\.so": *\([0-9]*\).*/\1/p' <<<"$manifest")
got_crc=$(gzip -c <"$workdir/libphoenix.so" | tail -c8 | od -An -N4 -tu4 | tr -d ' \n')
if [[ -z "$want_crc" || "$want_crc" != "$got_crc" ]]; then
	echo "Loader CRC mismatch (site says '$want_crc', got '$got_crc'); it changed while updating, try again" >&2
	exit 1
fi
loader_sha=$(sha256sum "$workdir/libphoenix.so" | cut -d' ' -f1)
license_sha=$(sha256sum "$workdir/LICENSE" | cut -d' ' -f1)

new_ver=$current_ver
new_rel=$((current_rel + 1))

if [[ "$latest_ver" != "$current_ver" || "$latest_distro" != "$current_distro" || "$channel" != "$current_channel" ]]; then
	echo "Updating $current_ver ($current_distro) -> $latest_ver ($latest_distro)"
	new_ver=$latest_ver
	new_rel=1
	sed -i "s/^_distro=.*/_distro=$latest_distro/; s/^_channel=.*/_channel=$channel/; s/^sha256sums=('[0-9a-f]*'/sha256sums=('$app_sha'/" "$pkgbuild"
else
	echo "Updating loader $current_loader -> $latest_loader"
fi

sed -i \
	-e "s/^pkgver=.*/pkgver=$new_ver/" \
	-e "s/^pkgrel=.*/pkgrel=$new_rel/" \
	-e "s/^_loader=.*/_loader=$latest_loader/" \
	-e "s/^_sunbird=.*/_sunbird=$sunbird_commit/" \
	-e "/^sha256sums=/{n;s/'[0-9a-f]*'/'$loader_sha'/;n;s/'[0-9a-f]*'/'$license_sha'/}" \
	"$pkgbuild"

makepkg --printsrcinfo >.SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.distro ./*.so ./LICENSE-*
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to $new_ver-$new_rel (loader $latest_loader)"

echo "Updated to $new_ver-$new_rel and committed."

# Exit code 10 tells check-and-push-aur.sh that a new version was built and committed
# (0 = already up to date, anything else = error). The built package is left in place for it to install.
exit 10
