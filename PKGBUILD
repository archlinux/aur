# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=qt6-glassqml
pkgver=0.1.0
pkgrel=1
pkgdesc='Frosted-glass text and surfaces for Qt Quick'
arch=('x86_64')
url='https://github.com/alexindigo/glassqml'
license=('LGPL-3.0-or-later')
depends=('qt6-base' 'qt6-declarative')
makedepends=('cmake' 'ninja' 'qt6-shadertools')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('aa3066540f3f614ff95c12d47daf2adb6a6292865d0a254317da4cf4ac958f42')

build() {
    cmake -B build -S "$srcdir/glassqml-$pkgver" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
