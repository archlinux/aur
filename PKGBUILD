# Maintainer:  Andrew O'Neill <andrew at haunted dot sh>
# Contributor: Kevin Slagle <kjslag at gmail dot com>

pkgname=regina-normal
pkgver=8.0
pkgrel=1
pkgdesc='Software for low-dimensional topology'
arch=('x86_64')
url='https://regina-normal.github.io'
license=('GPL-3.0-or-later')
depends=('gmp' 'graphviz' 'libxml2' 'lmdb' 'python3' 'qt6-base' 'qt6-svg' 'xz' 'zlib')
makedepends=('cmake' 'shared-mime-info')
source=("https://github.com/${pkgname}/regina/archive/regina-${pkgver}.tar.gz")
sha256sums=('4b5b15a8df3acf5134c2b9926a3ad71b68ae530571d3b3732f1437dfe11e5b61')

build() {
  local cmake_options=(
    -B build
    -S "regina-regina-${pkgver}"
    -W no-dev
    -D CMAKE_BUILD_TYPE=Release
    -D CMAKE_INSTALL_PREFIX=/usr
    -D REGINA_KVSTORE=lmdb
  )

  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
}
