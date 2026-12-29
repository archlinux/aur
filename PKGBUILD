# Maintainer: Peter Mattern <pmattern at arcor dot de>
# Co-Maintainer: Chih-Hsuan Yen <base64_decode("eXUzYWN0eHQydHR0ZmlteEBjaHllbi5jYwo=")>

_pkgname=lxqt-archiver
pkgname="${_pkgname}"-git
pkgver=1.5.0.r4.gbca9033
pkgrel=1
pkgdesc='A simple & lightweight desktop-agnostic Qt file archiver'
arch=('i686' 'x86_64' 'aarch64')
url="https://lxqt.org"
license=('GPL-2.0-only')
depends=('libfm-qt-git' 'glib2' 'json-glib')
makedepends=('git' 'cmake' 'qt6-tools' 'lxqt-build-tools-git')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+https://github.com/lxqt/${_pkgname}.git")
sha256sums=('SKIP')

pkgver() {
  cd ${_pkgname}
  git describe --always | sed "s/-/.r/;s/-/./"
}

build() {
  rm -Rf build && mkdir -p build
  cd build
  cmake ../${_pkgname} -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib
  make
}

package() {
  cd build
  make DESTDIR="${pkgdir}" install
}
