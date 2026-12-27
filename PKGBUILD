# Maintainer: Ateles <mutablethings@riseup.net>
# Contributor: undevdecatos
# Contributor: Gavin Lloyd <gavinhungry@gmail.com>
# Contributor: Tomas Kramar <kramar[dot]tomas[at]gmail[dot]com>
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=hdaps-gl
pkgver=0.0.7
pkgrel=4
pkgdesc='ThinkPad HDAPS OpenGL monitor'
arch=('i686' 'x86_64')
url='http://hdaps.sourceforge.net'
license=('GPL2')
depends=('freeglut')
makedepends=('glu')
source=("https://github.com/linux-thinkpad/hdaps-gl/releases/download/${pkgver}/${pkgname}-${pkgver}.tar.xz"
        'configure.ac.patch')
sha256sums=('2c75100929876ba0b9a671853da73957b8d49bfc2c93bcc53f11e3fb9eadb035'
            '1ebe32c9c6f53727f45185c86f1c1aa4a74acf7b0f2d2247400f96597776c9c5')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}" || exit 1
  patch -p0 < "${srcdir}/configure.ac.patch"
  autoreconf --force --install
  ./configure
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}" || exit 1
  make
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}" || exit 1
  make DESTDIR="$pkgdir" prefix=/usr install
  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
