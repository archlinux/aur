# Maintainer: Popolon < popolon (@L popolon d0t org>

pkgname=termbox2
pkgver=2.7.0
pkgrel=1
pkgdesc="terminal I/O library"
arch=($CARCH)
url="https://github.com/termbox/termbox2"
license=('MIT')
provides=("${pkgname%-git}" 'libtermbox2.so')
conflicts=("${pkgname%-git}" 'termbox')
source=("https://github.com/termbox/termbox2/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('174134a438a83b8bcd7d19a7797fcc3f6e8cdf1144fa8c24bc5533c0d34e282f')

build() {
  cd ${srcdir}/${pkgname}-${pkgver}/
  make PREFIX=/usr
}

package() {
  cd ${srcdir}/${pkgname}-${pkgver}/
   make DESTDIR="${pkgdir}" prefix=/usr install
   make DESTDIR="${pkgdir}" prefix=/usr install_so
  install -Dvm 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dvm 644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
