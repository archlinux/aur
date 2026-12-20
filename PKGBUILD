# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nec2c
pkgver=1.3.3
pkgrel=1
pkgdesc="Antenna simulator, a C translation of the NEC2 Numerical Electromagnetics Code"
arch=('x86_64' 'aarch64')
url="https://github.com/KJ7LNW/nec2c"
license=('GPL-3.0-only')
depends=('glibc')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('73cb820c2d00abb97e5d43819a12ebc49729df639557e911fb65df0c094d9231')

prepare() {
  cd "${pkgname}-${pkgver}"
  autoreconf -fi
}

build() {
  cd "${pkgname}-${pkgver}"
  ./configure --prefix=/usr
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  install -Dm644 README NEC2-bug.txt -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 Input/* -t "${pkgdir}/usr/share/doc/${pkgname}/examples"
}
