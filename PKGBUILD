# Maintainer: Hydranix <hydranix@gmx.com>

pkgname=benchscope
pkgver=0.1.0
pkgrel=1
pkgdesc="Low-latency viewer for USB microscopes on the electronics repair bench"
arch=('x86_64' 'aarch64')
url="https://github.com/hydranix/benchscope"
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'kirigami'
  'libgcc'
  'libjpeg-turbo'
  'libstdc++'
  'qqc2-desktop-style'
  'qt6-base'
  'qt6-declarative'
  'systemd-libs'
)
makedepends=('cmake' 'extra-cmake-modules' 'ninja' 'qt6-shadertools')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('241f49a5d3867bd072a1a052dbaee22224bf5491d974bd97585451a9241c8149')

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBENCHSCOPE_BUILD_TESTS=ON
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
