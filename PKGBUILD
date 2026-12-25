pkgbase=libaaruformat
pkgname=(libaaruformat aaruformattool)
pkgver=1.0.0
pkgrel=1
pkgdesc="Library for reading and writing AaruFormat disk images"
arch=('x86_64')
url="https://github.com/aaru-dps/libaaruformat"
license=('LGPL-2.1-only')
makedepends=('cmake' 'git' 'ninja' 'argtable3' 'icu')
source=("libaaruformat::git+${url}.git#tag=v${pkgver}")
b2sums=('9c6cd64d453dc0b8e3acc330ae5501caae03042e218f8b539b28b49c3e19e3b82dd00527f9c61574f1d54e1f410b3fa97c47d738277a30d32129bb0d99cd326c')

prepare() {
	cd "$srcdir/${pkgbase}"
	git submodule update --init
}

build() {
	cd "$srcdir/${pkgbase}"
	cmake -B build -S . \
	  -DCMAKE_BUILD_TYPE=Release \
	  -DCMAKE_INSTALL_PREFIX=/usr \
	  -DBUILD_SHARED_LIBS=ON \
	  -DBUILD_TOOL=ON \
	  -G Ninja
	cmake --build build
}

check() {
	cd "$srcdir/${pkgbase}"
	ctest --verbose
}

package_libaaruformat() {
	depends=()

	cd "$srcdir/${pkgbase}"
	install -Dm644 -t "$pkgdir/usr/include" include/aaru.h include/aaruformat.h
	cp -r include/aaruformat "$pkgdir/usr/include"

	install -Dm755 build/libaaruformat.so* -t "$pkgdir/usr/lib"
}

package_aaruformattool() {
	pkgdesc="Command-line tool for inspecting and manipulating AaruFormat disk images (dangerous!)"
	depends=('libaaruformat' 'argtable3' 'icu')

	cd "$srcdir/${pkgbase}"
	install -Dm755 build/tool/aaruformattool -t "$pkgdir/usr/bin"
}
