# Maintainer: clague <93119153+clague@users.noreply.github.com>
# Contributor: Zaros <kuzidiaolewc@outlook.com>

_pkgname=obs-bilibili-stream
pkgname="${_pkgname}-git"
pkgver=2.2.0.r0.g2c6d595
pkgrel=1
pkgdesc="Bilibili stream plugin for OBS Studio (Scan QR code to login, update room info, and get RTMP info)"
arch=('x86_64')
url="https://github.com/Zarosmm/obs-bilibili-stream"
license=('GPL-2.0-or-later')
depends=('obs-studio' 'curl' 'qt6-base')
makedepends=('git' 'cmake' 'ninja')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-bin")
options=('!debug')
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cmake -B build -S "${_pkgname}" \
    -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DENABLE_QT=ON \
    -DENABLE_FRONTEND_API=ON \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  # The original CMakeLists.txt has a redundant install rule that puts
  # files in /usr/obs-plugins/64bit. We remove it to keep the package clean
  # and follow Arch Linux standards (/usr/lib/obs-plugins/).
  rm -rf "${pkgdir}/usr/obs-plugins"
}
