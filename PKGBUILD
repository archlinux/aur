# Maintainer: silverhikari <kerrickethan@gmail.com>
pkgname=trizbort-qt
pkgver=1.1
pkgrel=1
pkgdesc="C++/Qt port of Trizbort, an interactive fiction Mapper"
arch=("x86_64")
url="https://jxself.org/trizbort-qt.shtml"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'hicolor-icon-theme')
makedepends=('cmake')
provides=("trizbort-qt")
source=("https://jxself.org/${pkgname}/${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=("7d7d91471952a50a5f799a9b937bfd41f2027257bd5a0cf61416146b1e2d1eb4")

build() {
  local cmake_options=(
    -B build
    -S $pkgname-$pkgver
    -W no-author
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
