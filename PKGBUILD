# Maintainer: Antonio Rojas <arojas@archlinux.org>

pkgname=fiery
pkgver=2.0.0
pkgrel=1
epoch=1
pkgdesc='A convergent web browser'
url='https://mauikit.org/'
arch=(x86_64)
license=(LGPL-3.0-only)
depends=(glibc
         hicolor-icon-theme
         kcoreaddons
         ki18n
         libstdc++
         mauikit
         mauikit-filebrowsing
         qt6-base
         qt6-declarative
         qt6-webengine)
makedepends=(extra-cmake-modules)
groups=(maui)
source=(https://download.kde.org/stable/maui/$pkgname/$pkgver/maui-$pkgname-$pkgver.tar.xz)
sha256sums=('19b0cd70175296d64fca24df2a85b189ab0459527bd0ffc6e784e4e005524785')

prepare() {
  sed -i '/find_package(Qt6WebEngineQuick REQUIRED)/a find_package(Qt6CorePrivate REQUIRED)\nfind_package(Qt6WebEngineQuickPrivate REQUIRED)' maui-$pkgname-$pkgver/CMakeLists.txt
}

build() {
  cmake -B build -S maui-$pkgname-$pkgver
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
