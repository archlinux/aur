# Maintainer: Michael Hansen <zrax0111 gmail com>

pkgname=qtextpad
pkgdesc="Lightweight cross-platform text editor using KF6's syntax highlighting repository."
pkgver=2.1
pkgrel=1
arch=('i686' 'x86_64')
url='https://github.com/zrax/qtextpad'
license=('GPL3')
depends=('syntax-highlighting')
makedepends=('cmake')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${pkgver}.tar.gz")
sha256sums=('d07ebd16fe8f697427153533a5af9dff36f10e6851945679e8327a27c67bb1d9')

build() {
    cmake -B build \
          -DQT_VERSION_MAJOR=6 \
          -DCMAKE_BUILD_TYPE=Release \
          -DCMAKE_INSTALL_PREFIX=/usr \
          "${srcdir}/${pkgname}-${pkgver}"

    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
}
