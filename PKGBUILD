# Maintainer: Peter Mattern <pmattern at arcor dot de>
# Co-Maintainer: Chih-Hsuan Yen <base64_decode("eXUzYWN0eHQydHR0ZmlteEBjaHllbi5jYwo=")>
# Contributor: Marcin Mikołajczak <me@m4sk.in>
# Contributor: Jerome Leclanche <jerome@leclan.ch>

_pkgname=lximage-qt
pkgname="${_pkgname}"-git
pkgver=2.5.0.r8.g1ecc01b
pkgrel=1
pkgdesc='The LXQt image viewer'
arch=('i686' 'x86_64' 'aarch64')
url="https://github.com/lxqt/${_pkgname}"
license=('GPL-2.0-only')
depends=('libfm-qt-git' 'libxfixes' 'qt6-svg' 'hicolor-icon-theme')
optdepends=(
  'qt6-imageformats: support for additional image formats (WEBP, TIFF, etc.)'
  'kimageformats: support for additional image formats (PCX, XCF, HEIF, etc.)'
)
makedepends=('git' 'cmake' 'qt6-tools' 'lxqt-build-tools-git')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd ${_pkgname}
  git describe --always | sed "s/-/.r/;s/-/./"
}

build() {
  rm -Rf build && mkdir build
  cd build
  cmake ../${_pkgname} -DCMAKE_INSTALL_PREFIX=/usr
  make
}

package() {
  cd build
  make DESTDIR="${pkgdir}" install
}
