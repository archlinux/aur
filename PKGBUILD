# Maintainer: Mattias Andrée <m@`base64 -d`(bWFhbmRyZWU).se>
pkgname=xrosk
pkgver=1.2
pkgrel=1
pkgdesc="Keyboard emulator from X"
arch=('x86_64')
url="https://codeberg.org/maandree/xrosk"
license=('custom:ISC')
depends=(libsimple libutf8 libxcb libxkbcommon libxkbcommon-x11)
source=(xrosk-$pkgver.tar.gz::${url}/archive/${pkgver}.tar.gz)
sha256sums=(48b50e007191326b8bf190a9ba97720757faba96982266cb0baee5aa6b4a5107)

build() {
  cd "${srcdir}/xrosk"
  make DESTDIR="${pkgdir}/" PREFIX=/usr
}

package() {
  cd "${srcdir}/xrosk"
  make DESTDIR="${pkgdir}/" PREFIX=/usr install
}
