# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=qt6-fioqml
pkgver=0.1.0
pkgrel=1
pkgdesc='Folder listings and file operations for Qt 6 QML, without KDE or Widgets'
arch=('x86_64')
url='https://github.com/alexindigo/fioqml'
license=('LGPL-3.0-or-later AND LGPL-2.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base' 'qt6-declarative')
makedepends=('cmake' 'ninja')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d7a7111b53c44145b7a8de593e8b246326b50af9dcfa73bccaa9104a7b03a865')

build() {
    cmake -S "fioqml-$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
