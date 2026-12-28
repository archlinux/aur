# Maintainer: taotieren <admin@taotieren.com>

pkgname=wireless-device-battery-monitor
pkgver=1.1.5
pkgrel=1
pkgdesc='Show battery levels of wireless mice, keyboards and headsets in the system tray'
arch=($CARCH)
url='https://github.com/krisgfx9/Wireless-Device-Battery-Monitor'
license=('LGPL-3.0-or-later')
provides=(
  ${pkgname}
)
conflicts=(
  ${pkgname}
)
replaces=()
depends=(
  cairo
  gtk4
)
makedepends=(
  cmake
  git
  ninja
  pkgconf
)
optdepends=()
options=('!debug')
install=
source=("${pkgname}::git+${url}.git#tag=v${pkgver}")
sha256sums=('77c06f3a04eb0b5f8e9d966abfecbb22a5d9a3feb407501d87e64ed2684cbb02')

prepare() {
  git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
  cd "${srcdir}"/${pkgname}/
  # see：https://wiki.archlinux.org/title/CMake_package_guidelines
  cmake -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBEXECDIR=lib \
    -DWB_BUILD_LINUX=ON \
    -DWB_BUILD_WINDOWS=OFF \
    -DWB_BUILD_TESTS=ON \
    -Wno-author \
    -B build \
    -G Ninja
    
  ninja -C build
}

check() {
  cd "${srcdir}"/${pkgname}/
  ninja -C build test
}

package() {
  DESTDIR="${pkgdir}" ninja -C "${srcdir}"/${pkgname}/build install
}
