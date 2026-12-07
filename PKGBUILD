# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Carlchristian Eckert <carli-eckert at gmx dot de>

_name=pngwriter
pkgname="${_name}-git"
pkgver=0.7.0.r33.g7ba43d2
pkgrel=1
pkgdesc="A C++ library for creating PNG images"
arch=('x86_64')
url="https://${_name}.sourceforge.net/"
install=${pkgname}.install
license=('GPL-2.0-or-later')
provides=("${_name}")
conflicts=("${_name}")
depends=('libpng' 'freetype2')
makedepends=('git' 'cmake')
options=('staticlibs')

source=("${_name}::git+https://github.com/${_name}/${_name}.git")
sha256sums=('SKIP')

pkgver() {
    cd ${_name}
    git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build(){
    cd ${_name}
    cmake -DCMAKE_INSTALL_PREFIX=/usr .
    make
}

package() {
    cd ${_name}
    make DESTDIR="${pkgdir}" install
}

