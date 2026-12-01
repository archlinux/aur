# Contributor: Colin Woodbury <colin@fosskers.ca>

pkgname=vend
pkgver=0.4.0
pkgrel=1
pkgdesc="A simple Common Lisp dependency manager."
arch=('x86_64')
url="https://github.com/fosskers/vend"
license=("MPL-2.0")
depends=('ecl')
makedepends=()
provides=()
options=('!strip')
source=("https://github.com/fosskers/vend/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1807c359e921fad63730e07663bfe51d80153cfda81523c1cbff3e0e5d0a3af3')

build() {
	cd vend-$pkgver
	ecl --load build.lisp
}

package() {
	cd vend-$pkgver
	install -Dm755 vend -t "$pkgdir/usr/bin"
}
