# Maintainer: Peter Mattern <pmattern at arcor dot de>
# Co-Maintainer: Chih-Hsuan Yen <base64_decode("eXUzYWN0eHQydHR0ZmlteEBjaHllbi5jYwo=")>
# Contributor: Jerome Leclanche <jerome@leclan.ch>

_pkgname=screengrab
pkgname="${_pkgname}"-git
pkgver=3.3.0.r9.gb25f3ec
pkgrel=1
pkgdesc='Cross-platform tool for grabbing screenshots of your desktop'
arch=('i686' 'x86_64' 'aarch64')
url='https://github.com/lxqt/screengrab'
license=('GPL-2.0-only')
depends=('kwindowsystem' 'libqtxdg-git' 'hicolor-icon-theme' 'layer-shell-qt')
makedepends=('git' 'cmake' 'qt6-tools' 'lxqt-build-tools-git')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}"/${_pkgname}
  git describe --always | sed "s/-/.r/;s/-/./"
}

build() {
  rm -Rf build && mkdir build
  cd build
  cmake ../${_pkgname} \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib
  make
}

package() {
  cd build
  make install DESTDIR="${pkgdir}"
}
