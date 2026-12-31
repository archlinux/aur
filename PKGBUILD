# Maintainer: Mattias Andrée <m@`base64 -d`(bWFhbmRyZWU).se>
pkgname=xrosk
pkgver=1.2.1
pkgrel=1
pkgdesc="Keyboard emulator from X"
arch=('x86_64')
url="https://codeberg.org/maandree/xrosk"
license=('custom:ISC')
depends=(libsimple libutf8 libxcb libxkbcommon libxkbcommon-x11)
source=(xrosk-$pkgver.tar.gz::${url}/archive/${pkgver}.tar.gz)
sha256sums=(878661659a3fd8b48311d04a8b06a739488da37cfd8662f01ddc561511aee8ad)

build() {
  cd "${srcdir}/xrosk"
  make DESTDIR="${pkgdir}/" PREFIX=/usr
}

package() {
  cd "${srcdir}/xrosk"
  make DESTDIR="${pkgdir}/" PREFIX=/usr install
}
