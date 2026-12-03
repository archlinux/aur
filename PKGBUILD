# Maintainer: Jakob Hellermann <jakob.hellermann@protonmail.com>

pkgname=obs-pwvideo
pkgver=0.2.4
pkgrel=1
pkgdesc="OBS Plugin for generic PipeWire video sources"
arch=('x86_64')
url="https://github.com/hoshinolina/obs-pwvideo"
license=('GPL-2.0-or-later')
depends=('libpipewire' 'obs-studio' 'glibc')
makedepends=('cmake' 'simde')
source=("$pkgname::https://github.com/hoshinolina/$pkgname/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('7239d08601b458b963c6e8b7be6f8a4f37a8b91506a81a873e98ef536ff3b18c')

build() {
	local cmake_options=(
		-B build
		-S $pkgname-$pkgver
		-W no-dev
		-D CMAKE_BUILD_TYPE=None
		-D CMAKE_INSTALL_PREFIX=/usr
		-D CMAKE_C_FLAGS="${CFLAGS} -DNDEBUG" # fix source reference
	)
	cmake "${cmake_options[@]}"
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
