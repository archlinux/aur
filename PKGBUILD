# Maintainer: injiniero <sslapp at gmail dot com>
pkgname=scid-vs-qt-git
pkgver=5.04.1.r438.23f7f57
pkgrel=1
pkgdesc="Chess database and analysis program, a Qt 6 version of Scid vs PC"
arch=(x86_64)
url="https://sourceforge.net/projects/scid-vs-qt"
license=('GPL-2.0-or-later')
depends=(qt6-base zlib qt6-quick3d qt6-multimedia hicolor-icon-theme)
makedepends=(git cmake ninja)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=($pkgname::git+https://git.code.sf.net/p/scid-vs-qt/code)
sha256sums=('SKIP')

pkgver() {
	cd "$pkgname"
	local _ver
	_ver=$(sed -n 's/^project(.*VERSION \([0-9.]*\).*/\1/p' CMakeLists.txt)
	printf "%s.r%s.%s" "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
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
