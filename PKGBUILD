# Contributor: Colin Woodbury <colin@fosskers.ca>

pkgname=vend
pkgver=0.4.1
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
sha256sums=('8e6f9659858844b527c80c54c35e3ddfee7d6e936882268ffadf412a30b07f7d')

build() {
	cd vend-$pkgver
	ecl --load build.lisp
}

package() {
	cd vend-$pkgver
	install -Dm755 vend -t "$pkgdir/usr/bin"
}
