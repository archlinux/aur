#!/bin/sh

git pull

PKGBUILD_VERSION=$(cat PKGBUILD | grep 'pkgver=' | cut -d'=' -f2)
echo "Current PKGBUILD version:"
echo "$PKGBUILD_VERSION"

VERSION_RAW=$(curl --silent https://api.github.com/repos/metabase/metabase/releases/latest | jq -r '.tag_name')
echo "Latest Metabase version:"
echo "$VERSION_RAW"
VERSION=${VERSION_RAW:1}
echo "$VERSION"

if [ "$PKGBUILD_VERSION" != "$VERSION" ]; then
	read -n 1 -p "Newer version found, start download?" dl

	if [[ "$dl" == "" ]]
	then
	#case $yn in
	#	[Yy]* )

			# curl -O https://downloads.metabase.com/v$VERSION.x/metabase.jar
			curl -O https://downloads.metabase.com/$VERSION_RAW/metabase.jar

			sed -i "s/^pkgver=.*/pkgver=$VERSION/" PKGBUILD
			CHKSUM="$(b2sum metabase.jar | cut -d' ' -f1)"
			echo "$CHKSUM"

			read -p "Press a key to continue, copy the b2sum and paste in PKGBUILD"

			vim PKGBUILD
			makepkg --printsrcinfo > .SRCINFO

			read -p "Ready to commit?"

			git add .SRCINFO PKGBUILD
			git commit -m "Updated to $VERSION"
			git push
			#;;
	#esac
	fi

	echo "Cleanup"
	rm metabase.jar
fi
