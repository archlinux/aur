# Maintainer: Thai „RPGReki“ Chung <rpgreki@reki.wtf>
pkgname=obs-aitum-stream-suite
pkgver=1.2.7
pkgrel=3
pkgdesc="Plugin for OBS Studio to add Aitum"
url="https://aitum.tv/products/stream-suite"
license=('GPL-2.0-only')
arch=('x86_64')
depends=(
  'curl'
  'obs-studio'
  'qt6-base'
  'glibc'
  'libgcc'
  'libstdc++'
)
makedepends=(
  'cmake'
  'git'
)

source=("git+https://github.com/Aitum/${pkgname}.git#tag=${pkgver}")
sha256sums=('d6409e88480334418f8651ec3af61501e6038bd5e6d9b8bc8f7bad56c1ba7dca')

prepare() {
  cmake -B pkg -S ${srcdir}/${pkgname} \
    -DBUILD_OUT_OF_TREE=On \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_SHARED_LINKER_FLAGS="$LDFLAGS" \
    -DCMAKE_MODULE_LINKER_FLAGS="$LDFLAGS" \
    -Wno-dev
}

build() {
  cmake --build pkg
}

package() {
  DESTDIR="${pkgdir}" cmake --install pkg
}
