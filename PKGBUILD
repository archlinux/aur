# Maintainer: Guido Iodice <guido[dot]iodice[at]gmail[dot]com>

pkgname=kio-stash
pkgver=1.0
pkgrel=5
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
source=(
    'git+https://invent.kde.org/utilities/kio-stash.git?commit=6c69695b6ef6ffb91c77988c6cebfae57b401c72'
    'kio-stash-mr11.patch::https://invent.kde.org/utilities/kio-stash/-/merge_requests/11.patch')
sha256sums=('SKIP' 
            'SKIP'
)

prepare() {
cd "$srcdir/$pkgname"
patch -Np1 -i "$srcdir/kio-stash-mr11.patch"
}

build() {
  cmake -B build -S $pkgname \
    -DBUILD_TESTING=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
