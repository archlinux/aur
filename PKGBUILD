pkgname=shathree
pkgver=1.1.0
pkgrel=1
pkgdesc="SHA-3 library and standalone sha3sum, supporting SHAKE, KMAC, TupleHash, ParallelHash"
arch=('x86_64')
url="https://fossil.chungy.name/shathree"
conflicts=('sha3sum')
license=('CC0')
source=("${url}/tarball/version-${pkgver}/${pkgname}-${pkgver}.tar.gz")
b2sums=('9d056449fc27cc42c6ae0423ded61facbbefbeef6ce2ee694660e4d9c01680fa87399d787c24a1fd466d7d7008915578cdbbf3250e9be4641d225aec8cc974f3')

build() {
	cd "$pkgname-$pkgver"
	./configure --prefix=/usr
	make
}

check() {
	cd "$pkgname-$pkgver"
	make -k check
}

package() {
	cd "$pkgname-$pkgver"
	make DESTDIR="$pkgdir/" install
}
