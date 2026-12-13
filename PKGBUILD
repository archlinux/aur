# Maintainer: Kirill Zhumarin <kirill.zhumarin@gmail.com>
pkgname=libffshit-git
pkgver=0.0.2.r110.g274e6a9
pkgrel=1
pkgdesc='Library for reading Siemens phone filesystems from flash dumps'
arch=(x86_64)
url='https://github.com/siemens-mobile-hacks/libffshit'
license=(MIT)
depends=(fmt glibc libgcc libstdc++)
makedepends=(cmake git)
provides=("libffshit=$pkgver" libffshit.so)
conflicts=(libffshit)
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
	cd libffshit
	git describe --long --tags --match 'v[0-9]*' --abbrev=7 | sed 's/^v//;s/-/.r/;s/-/./g'
}

build() {
	cmake -B build -S libffshit \
		-DCMAKE_BUILD_TYPE=RelWithDebInfo \
		-DCMAKE_INSTALL_PREFIX=/usr
	cmake --build build --parallel "$(nproc)"
}

check() {
	c++ -std=c++17 -Ilibffshit/inc -Lbuild -Wl,-rpath,'$ORIGIN' -x c++ - -lffshit -o build/check-version <<'CPP'
#include <ffshit/version.h>
#include <iostream>

int main() {
	std::cout << FULLFLASH::get_libffshit_version() << '\n';
}
CPP
	build/check-version | grep -F "$(git -C libffshit rev-parse --short HEAD)"
}

package() {
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 libffshit/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
