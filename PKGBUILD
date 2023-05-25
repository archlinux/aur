# Maintainer: Antonio Rojas <arojas@archlinux.org>

pkgname=fiery
pkgver=1.1.0
pkgrel=1
pkgdesc='Mobile Git repository manager'
url='A convergent web browser'
arch=(x86_64)
license=(GPL3)
depends=(mauikit-filebrowsing qt5-webengine)
makedepends=(extra-cmake-modules)
groups=(maui)
source=(https://download.kde.org/stable/maui/$pkgname/$pkgver/$pkgname-$pkgver.tar.xz)
sha256sums=('fd9215a225a75975bd71515c3dfe90606ceaf48a27e9d411132bffce9f897c9a')

build() {
  cmake -B build -S $pkgname-$pkgver
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
