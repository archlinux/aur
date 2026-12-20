# Maintainer: Mattias Andrée <m@`base64 -d`(bWFhbmRyZWU).se>
pkgname=xrosk
pkgver=1.0
pkgrel=1
pkgdesc="Keyboard emulator from X"
arch=('x86_64')
url="https://codeberg.org/maandree/xrosk"
license=('custom:ISC')
depends=(libsimple libutf8 libxcb)
source=(xrosk-$pkgver.tar.gz::${url}/archive/${pkgver}.tar.gz)
sha256sums=(ef9c7ad9880e3d1cc6727e2f5ad67fdffda200720fa2bb370728ec292347fa85)

build() {
  cd "${srcdir}/xrosk"
  make DESTDIR="${pkgdir}/" PREFIX=/usr
}

package() {
  cd "${srcdir}/xrosk"
  make DESTDIR="${pkgdir}/" PREFIX=/usr install
}
