pkgbase=libaaruformat
pkgname=(libaaruformat aaruformattool)
_pkgver=1.0.0-beta.4
pkgver=${_pkgver/-/.}
pkgrel=1
pkgdesc="Library for reading and writing AaruFormat disk images"
arch=('x86_64')
url="https://github.com/aaru-dps/libaaruformat"
license=('LGPL-2.1-only')
makedepends=('cmake' 'git' 'ninja' 'argtable3' 'icu')
source=("libaaruformat::git+${url}.git#tag=v${_pkgver}")
b2sums=('5f2d1c100b7c8db30e67998300d38d329a0f22aae6335d4ccba2c3533ccd3f7211f45169b19e62fcf37b2a9dbb887e1eac0ca70933bb1d8989fe81556b85aeb1')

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
