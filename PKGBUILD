# Maintainer: Aethar <elliott.ashby88@gmail.com>

pkgname=onon-bin
_pkgname=onon
pkgver=0.15.2
pkgrel=1
pkgdesc="A quiet reader for the keyboard, built on MuPDF and configured with Lua"
arch=('x86_64' 'aarch64')
url="https://github.com/Aethar01/onon"
license=('AGPL-3.0-only')
depends=('glibc' 'gtk3' 'hicolor-icon-theme' 'libstdc++' 'libx11')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('8af6bdfc7d356db470142d3ad22f622bc01e2c2828685729107a0e050d039c7b')
sha256sums_aarch64=('892e626a615753e6a87a8ad4ea0a7204a6ffd68121a3b25f602d18ecfd781f58')

package() {
	cd "$_pkgname-$pkgver-linux-$CARCH"
	install -Dm755 bin/onon "$pkgdir/usr/bin/onon"
	install -Dm755 lib/onon/libSDL3.so.0 "$pkgdir/usr/lib/onon/libSDL3.so.0"
	install -Dm644 share/applications/onon.desktop "$pkgdir/usr/share/applications/onon.desktop"
	install -Dm644 share/icons/hicolor/scalable/apps/onon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/onon.svg"
	install -Dm644 share/icons/hicolor/256x256/apps/onon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/onon.png"
	install -Dm644 share/licenses/onon/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
