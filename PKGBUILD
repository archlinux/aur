# Maintainer: hyperpuncher
pkgname=leantube-bin
pkgver=0.16.0
pkgrel=1
pkgdesc='lightweight native YouTube client for TV and desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/hyperpuncher/leantube'
license=('MIT AND Zlib AND ISC AND OFL-1.1')
depends=('curl' 'glibc' 'hicolor-icon-theme' 'mpv' 'sdl3' 'sdl3_image'
	'sdl3_ttf' 'zlib')
provides=("leantube=$pkgver")
conflicts=('leantube')
options=('!strip' '!debug')
source_x86_64=("$pkgname-$pkgver-linux-x64.tar.zst::$url/releases/download/v$pkgver/leantube-linux-x64.tar.zst")
source_aarch64=("$pkgname-$pkgver-linux-arm64.tar.zst::$url/releases/download/v$pkgver/leantube-linux-arm64.tar.zst")
sha256sums_x86_64=('a67d2badfa08d9dd8ee16c56bec1544f11bf7943db57554010a55fd9dea93477')
sha256sums_aarch64=('420136932f26983d0e7cbc9339585a2d8eb53e806819c69df8a66b3663382ae1')

package() {
	cd "$srcdir" || return 1
	sh packaging/linux/install.sh "$pkgdir" "$pkgname"
}
