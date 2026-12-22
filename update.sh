#!/bin/bash

cd $(dirname $0)

git pull

PKGBUILD_VERSION_RAW=$(cat PKGBUILD | grep 'pkgver=' | cut -d'=' -f2)
# Replace the _ with -
PKGBUILD_VERSION=${PKGBUILD_VERSION_RAW/_/-}
echo "Current PKGBUILD version:"
echo "$PKGBUILD_VERSION"

echo "Downloading latest update json"
UPDATE_PATH="tauri-update-beta.json"
curl -O --silent https://plexamp.plex.tv/desktop/"$UPDATE_PATH"

VERSION=$(jq -r '.version' "$UPDATE_PATH")

echo "Latest Plexamp Beta Linux version:"
echo "$VERSION"

# Replace the - with _ for AUR
VERSION_AUR=${VERSION/-/_}
#echo "$VERSION_AUR"


if [ "$PKGBUILD_VERSION" != "$VERSION" ]; then
	echo "Newer version found, starting download"
	LATEST_PACKAGE_X86_64=$(jq -r '.platforms."linux-x86_64".url' "$UPDATE_PATH")
	LATEST_PACKAGE_AARCH64=$(jq -r '.platforms."linux-aarch64".url' "$UPDATE_PATH")
	curl -O "$LATEST_PACKAGE_X86_64"
	curl -O "$LATEST_PACKAGE_AARCH64"
	
	sed -i "s/^pkgver=.*/pkgver=$VERSION_AUR/" PKGBUILD
	CHKSUM_X86_64="$(sha256sum Plexamp-"$VERSION"-x86_64.AppImage | cut -d' ' -f1)"
	sed -i "s/^sha256sums_x86_64=.*/sha256sums_x86_64=('$CHKSUM_X86_64')/;s/^pkgrel=.*/pkgrel=1/" PKGBUILD
	CHKSUM_AARCH64="$(sha256sum Plexamp-"$VERSION"-aarch64.AppImage | cut -d' ' -f1)"
	sed -i "s/^sha256sums_aarch64=.*/sha256sums_aarch64=('$CHKSUM_AARCH64')/;s/^pkgrel=.*/pkgrel=1/" PKGBUILD
	makepkg

	echo "Press enter to continue"
	read
	makepkg --printsrcinfo > .SRCINFO
	git add .SRCINFO PKGBUILD
	git commit -m "Updated to $VERSION"
	git push
fi

# Cleanup
echo "Remove artifacts?"
read
rm -rf Plexamp*.AppImage
rm -rf plexamp*.pkg.tar.zst
