# Maintainer:
_pkgname=bluestar-manager
pkgname=$_pkgname-bin
pkgver=1.1.7
pkgrel=1
options=(!strip)
pkgdesc="A powerful mod manager for Sonic Racing: CrossWorlds on PC"
arch=(x86_64)
install=bluestar.install
url="https://github.com/Red1Fouad/Crossworlds-mod-manager-RED1"
license=('None')
depends=("libexif" "fuse2" "libgdiplus" "libjpeg-turbo")
optdepends=(
	'steam: for Sonic Racing: CrossWorlds'
	'heroic-games-launcher: for Sonic Racing: CrossWorlds'
	)
source=("$_pkgname-$pkgver.AppImage::$url/releases/download/$pkgver/Bluestar.Manager.V${pkgver}Linux.AppImage"
	"bluestar.desktop"
	"$_pkgname"
	)
sha256sums=("99c5b09f8358b732f8ea7fa7dac9b3e7756dfdf649436dfd0f4bc58fd5f23b39"
	"SKIP"
	"SKIP")


package() {
	mkdir -p $pkgdir/opt/Bluestar-Manager
	mkdir -p $pkgdir/usr/bin
	if [[ -d "$srcdir/sqaushfs-root" ]]; then
		rm -rf "$srcdir/squashfs-root"
	fi
	chmod +x "$_pkgname-$pkgver.AppImage"
	./"$_pkgname-$pkgver.AppImage" --appimage-extract
	install -Dm644 $srcdir/squashfs-root/com.bluestar.manager.png $pkgdir/usr/share/icons/hicolor/256x256/apps/com.bluestar.manager.png
	cp -a $srcdir/squashfs-root/bluestar/. $pkgdir/opt/Bluestar-Manager/
	install -Dm644 $srcdir/bluestar.desktop $pkgdir/usr/share/applications/bluestar.desktop
	install -Dm755 -t "$pkgdir/usr/bin" ${_pkgname}
}
