# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
pkgname=svt-av2
pkgver=0.1.rc
pkgrel=1
epoch=
pkgdesc="SVT-AV2 is an open software encoder for AV2"
arch=('x86_64')
url="https://github.com/AOMediaCodec/SVT-AV2"
license=('BSD-3-Clause')
depends=('glibc')
makedepends=('git' 'cmake' 'ninja' 'nasm')
source=("${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver/.rc/-rc}.tar.gz")
sha256sums=('d00fd64154dda441ed1c065ad1e44267949189302814b6c556dd3b5f5d658672')

prepare() {
	cd "$srcdir/SVT-AV2-${pkgver/.rc/-rc}"
}

build() {
	cd "$srcdir"
	cmake -B build -S SVT-AV2-${pkgver/.rc/-rc} \
	-GNinja \
	-DCMAKE_BUILD_TYPE=None \
	-DCMAKE_INSTALL_PREFIX=/usr \
	-DCMAKE_C_FLAGS="${CFLAGS} -DNDEBUG" \
	-DCMAKE_CXX_FLAGS="${CXXFLAGS} -DNDEBUG" \
	-DCMAKE_SKIP_RPATH=ON

	cmake --build build
}

package() {
	cd "$srcdir"
	DESTDIR="${pkgdir}" cmake --install build
	install -Dm644 SVT-AV2-${pkgver/.rc/-rc}/LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
