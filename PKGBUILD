pkgname=umsfuse
pkgver=1.3.0
pkgrel=1
pkgdesc="FUSE driver and programs for UMSDOS"
arch=('x86_64')
url="https://fossil.chungy.name/umsfuse"
license=('ISC')
depends=('fuse3')
makedepends=('texinfo')
checkdepends=('python')
source=("${url}/tarball/version-${pkgver}/umsfuse-${pkgver}.tar.gz")
b2sums=('c171f364a3cefbff2d7ed11aee8c8cbb0c65132c8a3d5298618274446222d36ee2043d4bf4a221f31c750edc99a1b22b3ce0572eb395ee602e37cf64030a9413')

build() {
	cd "$pkgname-$pkgver"
	make
}

check() {
	cd "$pkgname-$pkgver"
	make -k test
}

package() {
	cd "$pkgname-$pkgver"
	make DESTDIR="$pkgdir/" PREFIX=/usr install
}
