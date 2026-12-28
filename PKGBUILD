# Maintainer: injiniero <sslapp at gmail dot com>
pkgname=scid-vs-qt-git
pkgver=5.0.r287.2af8d45
pkgrel=1
pkgdesc="Chess database and analysis program, a Qt 6 version of Scid vs PC"
arch=(x86_64)
url="https://sourceforge.net/projects/scid-vs-qt"
license=('GPL-2.0-or-later')
depends=(qt6-base zlib qt6-quick3d qt6-multimedia hicolor-icon-theme)
makedepends=(git cmake ninja)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=($pkgname::git://git.code.sf.net/p/scid-vs-qt/code)
sha256sums=('SKIP')

pkgver() {
	cd "$pkgname"
	printf "5.0.r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
	cd "$pkgname"
	cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
	cmake --build build
}

package() {
	cd "$pkgname"
	cmake --install build --prefix "${pkgdir}/usr"
}
