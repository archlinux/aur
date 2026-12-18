# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
pkgname=svt-av2-git
pkgver=0.1.rc.r114.g1650875
pkgrel=1
epoch=
#pkgdesc="SVT-AV2 is an open software encoder for AV2"
arch=('x86_64')
url="https://github.com/AOMediaCodec/SVT-AV2"
license=('BSD-3-Clause')
depends=('glibc')
makedepends=('git' 'cmake' 'ninja' 'nasm')
provides=("${pkgname::-4}")
conflicts=("${pkgname::-4}")
source=("${pkgname::-4}::git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/${pkgname::-4}"
	git describe --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/v//'
}

prepare() {
	cd "$srcdir/${pkgname::-4}"
}

build() {
	cd "$srcdir"
	cmake -B build -S ${pkgname::-4} \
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
	install -Dm644 ${pkgname::-4}/LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
