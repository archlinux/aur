pkgname=ufatfs
pkgver=1.0.2
pkgrel=1
pkgdesc="Unix overlay file system for VFAT/exFAT"
arch=('x86_64')
url="https://fossil.chungy.name/ufatfs"
license=('ISC')
depends=('fuse3')
makedepends=('texinfo')
source=("${url}/tarball/version-${pkgver}/ufatfs-${pkgver}.tar.gz")
b2sums=('26dccdfae17fdd36cb1e1b2c08237cbd2abe877f2b746c796033e864ce2d389ebf080237b320c5a31cfe4e4864ca06f27d9f11cd17f02787342d1cf573f49d9e')

build() {
	cd "$pkgname-$pkgver"
	./configure --prefix=/usr \
                    --disable-internal-sqlite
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
