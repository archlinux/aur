# Maintainer: Naxels <naxels at gmail dot com>

pkgname=plexamp-beta-appimage-beta
pkgver=4.75.0_beta.20
pkgrel=1
pkgdesc="Modern music client for Plex with new backend on the Beta channel"
provides=('plexamp')
conflicts=('plexamp' 'plexamp-bin' 'plexamp-appimage' 'plexamp-beta-appimage')
arch=('x86_64' 'aarch64')
depends=('fuse2')
url="https://plexamp.com"
options=(!strip)
_desktop_name=Plexamp.desktop
_filename=Plexamp-${pkgver/_/-}-${CARCH}.AppImage
source_x86_64=(
  https://plexamp.plex.tv/desktop/${_filename}
)
source_aarch64=(
  https://plexamp.plex.tv/desktop/${_filename}
)
sha256sums_x86_64=('9b94be612f5f2a3acd3109032d5a88c31c79d9f1a3906d2cd7b0b795fb6fb859')
sha256sums_aarch64=('06a12297e8a04417a061a99522726cbdd721e9c24b4f309358b6f794d6b36343')


prepare() {
	cd "$srcdir"
	rm -rf squashfs-root
	chmod +x $_filename
	./$_filename --appimage-extract
	sed -i -e "s|Exec=.\+|Exec=env LD_PRELOAD=/usr/lib/libwayland-client.so /usr/bin/Plexamp.AppImage %u|" squashfs-root/${_desktop_name}
}

package() {
	echo "Starting install"
	install -Dm755 $_filename "$pkgdir"/usr/bin/Plexamp.AppImage
	echo "Installing desktop launch file to $pkgdir/usr/bin/Plexamp.AppImage"
	install -Dm755 squashfs-root/${_desktop_name} "$pkgdir"/usr/share/applications/${_desktop_name}
	echo "Installing icons"
	for res in "32x32" "128x128" "256x256@2"; do
		install -Dm644 squashfs-root/usr/share/icons/hicolor/$res/apps/Plexamp.png $pkgdir/usr/share/icons/hicolor/$res/apps/Plexamp.png
	done
}
