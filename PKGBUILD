# Maintainer: Maarten Bezemer <maarten.bezemer@gmail.com>

pkgname=plasma6-runners-emojirunner
pkgver=3.1.0
pkgrel=1
pkgdesc="Search for emojis in Krunner and copy/paste them"
arch=('x86_64')
url=https://github.com/alex1701c/EmojiRunner
license=(GLP3)
depends=(xdotool krunner)
makedepends=(cmake extra-cmake-modules ki18n kcmutils)
source=("$url/archive/$pkgver.tar.gz")
sha256sums=('87d06e49634ca513ab330644c2e1256a76da638df8eef47511564e552f78409c')
install=plasma6-runners-emojirunner.install

build() {
	cmake -B build -S "EmojiRunner-$pkgver" \
		-Wno-dev \
		-DCMAKE_SKIP_RPATH=YES \
		-DCMAKE_BUILD_TYPE=None \
		-DBUILD_WITH_QT6=ON
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
