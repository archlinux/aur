# Maintainer: Maks Verver <maks at verver dot ch>
# Contributor: Dimitris Kiziridis <ragouel at outlook dot com>

pkgname=arcade-learning-environment
pkgver=0.12.1
pkgrel=1
pkgdesc='The Arcade Learning Environment (ALE) is a simple object-oriented framework that allows researchers and hobbyists to develop AI agents for Atari 2600 games'
arch=('x86_64')
url="https://github.com/Farama-Foundation/Arcade-Learning-Environment"
license=('GPL2')
depends=('sdl' 'zlib' 'gcc-libs')
makedepends=('cmake' 'nanobind')
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz"
  'disable-lto.patch'
)
sha256sums=('ade05f76416b4a49e8d6e5cc9bebb0745ae69f813aaeabe5813043f288db8ab3'
            'af9e8515524694fcf925b9d9875fdc007fc157500ee33be936750d5bf415e304')

prepare() {
  cd "${srcdir}/Arcade-Learning-Environment-${pkgver}"

  patch -p2 -i "${srcdir}/disable-lto.patch"

  cmake -DSDL_SUPPORT=OFF -DBUILD_PYTHON_LIB=OFF -DCMAKE_INSTALL_PREFIX=/usr -B build
}

build() {
  cd "${srcdir}/Arcade-Learning-Environment-${pkgver}/build"
  make
}

package() {
  cd "${srcdir}/Arcade-Learning-Environment-${pkgver}/build"
  make DESTDIR="${pkgdir}" install
}

# vim:set ts=2 sw=2 et:
