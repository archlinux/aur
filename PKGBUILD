# Maintainer: Thorsten Roth <elthoro@gmx.de>
pkgname=fritzcallindicator
pkgver=0.11.0
pkgrel=1
pkgdesc='Show taskbar notifications for incoming calls from the Fritz!Box.'
arch=('i686' 'x86_64')
url='https://github.com/ElTh0r0/fritzcallindicator/'
license=('GPL-3.0-or-later')
makedepends=('cmake' 'qt6-tools')
depends=('qt6-base' 'qt6-multimedia' 'hicolor-icon-theme')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/ElTh0r0/$pkgname/archive/v$pkgver.tar.gz")
sha256sums=('7e8d6b546f4f5ba2ab0a7d893089564df973e24ef55b39c99f70d395c707d005')

build() {
    cmake -B build-cmake -S "${pkgname}-${pkgver}" \
      -DCMAKE_PREFIX_PATH=/usr/include/qt6 \
      -DCMAKE_INSTALL_PREFIX="/usr"
    cmake --build build-cmake
}

package() {
    DESTDIR="$pkgdir/" cmake --install build-cmake
}
