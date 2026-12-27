# Maintainer: Grady Link <aur@grady.link>
pkgname="scratch-everywhere"
_pkgver=2.0-alpha.1
pkgver=${_pkgver/-/}
pkgrel=1
pkgdesc="A custom Scratch runtime written in C++!"
arch=('any')
url="https://github.com/ScratchEverywhere/ScratchEverywhere"
license=('LGPL-3.0-only')
depends=('curl' 'mesa' 'glfw' 'libpulse' 'miniz' 'luajit' 'stb')
makedepends=('cmake' 'git')
source=("ScratchEverywhere-$_pkgver.tar.gz::https://github.com/ScratchEverywhere/ScratchEverywhere/archive/$_pkgver.tar.gz")
sha256sums=(a54ea237c2280f86189669c5c931052b72dc2cf338b2e103cfb915355af0c1a6)

build() {
	cd "ScratchEverywhere-$_pkgver"
	cmake -B build
	cmake --build build
}

package() {
	cd "ScratchEverywhere-$_pkgver"
	install -Dm755 build/scratch-pc $pkgdir/usr/bin/scratch-pc
	install -Dm644 gfx/linux/scratch-everywhere.desktop $pkgdir/usr/share/applications/scratch-everywhere.desktop
	install -Dm644 gfx/linux/scratch-everywhere.svg $pkgdir/usr/share/icons/hicolor/scalable/apps/scratch-everywhere.svg
}
