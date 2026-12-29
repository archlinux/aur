# Maintainer: sphekes <sphekes@qq.com>

pkgname=kerything
pkgver=2.10.0
pkgrel=1
pkgdesc='Fast file search for Linux block devices'
arch=('x86_64')
url='https://github.com/Reikooters/kerything'
license=('GPL-3.0-or-later')
depends=(
  'e2fsprogs'
  'glibc'
  'hicolor-icon-theme'
  'kcoreaddons'
  'kio'
  'kservice'
  'kxmlgui'
  'libgcc'
  'libstdc++'
  'onetbb'
  'qt6-base'
  're2'
  'systemd-libs'
  'util-linux-libs'
)
makedepends=(
  'cmake'
  'extra-cmake-modules'
  'ki18n'
  'ninja'
  'pkgconf'
)
checkdepends=('desktop-file-utils')
install='kerything.install'
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  'kerything.sysusers'
)
sha256sums=(
  'd31db604dfa4ecbfabd555aa4703a4b8058f3f064d68206ec4a91fca522b0695'
  '48c7f0f33eb8fd13c05fe26c2447b9f275061ee286e86b1b80cea98ba3c1503c'
)

build() {
  # Upstream omits _GLIBCXX_ASSERTIONS to avoid significant indexing/search overhead.
  CXXFLAGS="${CXXFLAGS//-Wp,-D_GLIBCXX_ASSERTIONS/} -DNDEBUG"
  CFLAGS+=" -DNDEBUG"

  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DKERYTHING_SYSTEMD_SYSTEM_UNIT_DIR=/usr/lib/systemd/system \
    -DKERYTHING_WITH_KF6=ON \
    -Wno-dev

  cmake --build build
}

check() {
  desktop-file-validate "$pkgname-$pkgver/net.reikooters.kerything.desktop"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 kerything.sysusers "$pkgdir/usr/lib/sysusers.d/kerything.conf"
}
