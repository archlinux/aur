# Maintainer: balaraz <balaraz@tuta.io>

pkgname=unity-test
pkgver=2.7.0
pkgrel=2
pkgdesc="Simple unit testing for C with fixtures extension"
arch=('x86_64')
url="https://github.com/throwtheswitch/unity"
license=('MIT')
makedepends=('cmake>=3.12', 'make')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e84eb301ca7967831e68b1728f911e87fa2d345d8ddb64f897bc2f2ee24a321c')

build() {
	cmake \
		-B build \
		-S "Unity-$pkgver" \
		-DCMAKE_BUILD_TYPE=None \
		-DUNITY_EXTENSION_FIXTURE=ON \
		-DCMAKE_INSTALL_PREFIX='/usr' \
		-Wno-dev
	make -C build
}

package() {
	make -C build install DESTDIR="$pkgdir"
	install -Dm 644 "Unity-$pkgver/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
