# Maintainer: Mattias Andrée <m@`base64 -d`(bWFhbmRyZWU).se>
pkgname=xrosk
pkgver=1.1
pkgrel=1
pkgdesc="Keyboard emulator from X"
arch=('x86_64')
url="https://codeberg.org/maandree/xrosk"
license=('custom:ISC')
depends=(libsimple libutf8 libxcb libxkbcommon libxkbcommon-x11)
source=(xrosk-$pkgver.tar.gz::${url}/archive/${pkgver}.tar.gz)
sha256sums=(5e01f1c44f55e79d53ad19b4a0aec4e862749e92e1bd2e4db93133c0f792b44f)

build() {
  cd "${srcdir}/xrosk"
  make DESTDIR="${pkgdir}/" PREFIX=/usr
}

package() {
  cd "${srcdir}/xrosk"
  make DESTDIR="${pkgdir}/" PREFIX=/usr install
}
