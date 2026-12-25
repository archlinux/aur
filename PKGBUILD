# Maintainer: Guido Iodice <guido[dot]iodice[at]gmail[dot]com>

pkgname=kio-stash
pkgver=1.0
pkgrel=4
pkgdesc='A kio slave and daemon to stash discontinuous file selections'
arch=(x86_64)
url="https://www.kde.org/"
license=(GPL2)
depends=(
    'kconfig'
    'kcoreaddons'
    'kdbusaddons'
    'ki18n'
    'kio'
    'qt6-base'
)
makedepends=(cmake extra-cmake-modules)
source=('git+https://invent.kde.org/utilities/kio-stash.git?commit=6c69695b6ef6ffb91c77988c6cebfae57b401c72')
sha256sums=('SKIP')

build() {
  cmake -B build -S $pkgname \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
