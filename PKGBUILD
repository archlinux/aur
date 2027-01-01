pkgname=shathree
pkgver="1.0.0"
pkgrel=1
pkgdesc="SHA-3 library and standalone sha3sum, supporting SHAKE, KMAC, TupleHash, ParallelHash"
arch=('x86_64')
url="https://fossil.chungy.name/shathree"
conflicts=('sha3sum')
license=('CC0')
source=("${url}/tarball/version-${pkgver}/${pkgname}-${pkgver}.tar.gz")
b2sums=('3875a911201623a2530d41b901d11f53fe95f8822da907948a5148a3b7536bd588a36884d36cea64a9242969da3d196f2c0cbd5cafd51516a530283b8e0f4c78')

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
