# Maintainer: clmb <clmb at coldmail dot xyz>

pkgname=crop-black-bars
pkgver=1.0.0
pkgrel=1
pkgdesc='Detect and remove letterbox/pillarbox black bars from videos using ffmpeg'
arch=('any')
url='https://github.com/lukerb52/crop-black-bars'
license=('GPL-3.0-or-later')
depends=('bash' 'ffmpeg')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('SKIP')

package() {
	cd "$pkgname-$pkgver"
	make DESTDIR="$pkgdir" PREFIX=/usr install
}
