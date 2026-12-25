# Maintainer: Ales Katona <almindor@gmail.com>

pkgname="mmapper"
pkgver="26.12.0"
pkgrel="1"
pkgdesc="MMapper2 is a MUD (Multi-User Dungeon) mapper especially written for the MUD MUME"
arch=('x86_64')
url='https://github.com/MUME/MMapper'
license=('GPL2')
depends=('qt6-base' 'qt6-multimedia' 'openssl' 'zlib')
makedepends=('cmake' 'git' 'glm')
optdepends=()
provides=('mmapper')
replaces=()
conflicts=()
options=(strip)
source=('https://github.com/MUME/MMapper/archive/refs/tags/v26.12.0.tar.gz'
        'glm-1.0.patch')
sha256sums=('f06ab5a5c14ed5597589612f9dc2379769a79ce751d301caaa5f78b9b82fd415'
            '4545034d791c3ba2ec9c404d5d4bc8079647b830c79bba41c3849ab1d12ca08e')

prepare() {
  cd "MMapper-${pkgver}"
  # Backport upstream glm 1.0 compatibility fix (MUME/MMapper#586), merged after v26.12.0 was tagged.
  # Drop this patch on the next release.
  patch -Np1 -i ../glm-1.0.patch
  mkdir -p build
}

build() {
  cd "MMapper-${pkgver}/build"
  cmake -S .. -DCMAKE_INSTALL_PREFIX=/usr -DWITH_UPDATER=OFF -DWITH_TESTS=OFF
  make
}

package() {
  cd "MMapper-${pkgver}/build"
  make DESTDIR="${pkgdir}" install
}
