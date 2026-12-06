pkgname=ufatfs
pkgver=1.0.1
pkgrel=1
pkgdesc="Unix overlay file system for VFAT/exFAT"
arch=('x86_64')
url="https://fossil.chungy.name/ufatfs"
license=('ISC')
depends=('fuse3')
makedepends=('texinfo')
source=("${url}/tarball/version-${pkgver}/ufatfs-${pkgver}.tar.gz")
b2sums=('a67a35fb8e146dc8806740ca253e2254bfc1e23f9460859ea9acc56bf7d0ed613b9734f8793223d26b8107f597ab1e583b0cfedf7745e4df35f77ae17ce5957a')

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
