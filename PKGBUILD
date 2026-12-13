# Maintainer: Kirill Zhumarin <kirill.zhumarin@gmail.com>
pkgname=ffnightman-git
pkgver=0.0.2.r72.g171713f
pkgrel=1
pkgdesc='Filesystem extractor for Siemens phone flash dumps'
arch=(x86_64)
url='https://github.com/siemens-mobile-hacks/ffnightman'
license=(MIT)
depends=(fmt glibc libffshit-git libgcc libstdc++ spdlog)
makedepends=(cmake git)
provides=("ffnightman=$pkgver")
conflicts=(ffnightman)
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
	cd ffnightman
	git describe --long --tags --match 'v[0-9]*' --abbrev=7 | sed 's/^v//;s/-/.r/;s/-/./g'
}

build() {
	cmake -B build -S ffnightman \
		-DCMAKE_BUILD_TYPE=RelWithDebInfo \
		-DCMAKE_INSTALL_PREFIX=/usr
	cmake --build build --parallel "$(nproc)"
}

check() {
	build/ffnightman --help > build/help.txt
	grep -F "$(git -C ffnightman rev-parse --short HEAD)" build/help.txt
	grep -F 'libffshit version:' build/help.txt
}

package() {
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 ffnightman/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	sed -n '/^Copyright (c)/,/^THE SOFTWARE\.$/p' ffnightman/inc/thirdparty/cxxopts.hpp \
		> "$pkgdir/usr/share/licenses/$pkgname/LICENSE.cxxopts"
}
