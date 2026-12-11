# Maintainer: Matheus Vilano <aur.negotiate177@passinbox.com>

pkgname=kwin-tilewaffle
pkgver=0.3.0
pkgrel=1
pkgdesc="Native KWin tiling enhancements with a configurable exceptions editor (Wayland)"
arch=('x86_64')
url="https://github.com/matheusvilano/tilewaffle"
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'kwin>=6.3'
  'qt6-base'
  'qt6-declarative'
  'qt6-tools'
  'kcoreaddons'
  'kconfig'
  'kconfigwidgets'
  'kcmutils'
  'kwidgetsaddons'
)
makedepends=('cmake>=3.20' 'extra-cmake-modules>=6.0' 'ninja')
checkdepends=('nodejs')
source=("tilewaffle-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('9e15ba8dee9f86bc817f05e57447eab402ed0b489a356824927c10c00bd8bf89')

build() {
  cmake -S "tilewaffle-${pkgver}" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DKDE_INSTALL_LIBDIR=lib \
    -DKDE_INSTALL_USE_QT_SYS_PATHS=ON
  cmake --build build
}

check() {
  node "tilewaffle-${pkgver}/tests/kwin-harness.js"
  cmake -S "tilewaffle-${pkgver}/tests" -B build-tests -G Ninja \
    -DCMAKE_BUILD_TYPE=None
  cmake --build build-tests
  ctest --test-dir build-tests --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "tilewaffle-${pkgver}/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "tilewaffle-${pkgver}/CHANGELOG.md" \
    "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
