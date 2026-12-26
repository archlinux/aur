# Maintainer: Hydranix <hydranix@gmx.com>

pkgname=benchscope-git
_pkgname=benchscope
pkgver=0.1.0.r0.gd69fc09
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
makedepends=('cmake' 'extra-cmake-modules' 'git' 'ninja' 'qt6-shadertools')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf '0.0.1.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cmake -S "$_pkgname" -B build -G Ninja \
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
