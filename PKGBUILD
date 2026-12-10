# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=listserialportsc
pkgver=1.4.0
pkgrel=1
pkgdesc="List serial ports with their USB vendor and product IDs (Arduino helper)"
arch=('x86_64' 'aarch64')
url="https://github.com/arduino/listSerialPortsC"
license=('LGPL-3.0-only')
depends=('glibc' 'libserialport')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('8769ddf5395c47744cde01cdf1d943a260b1dc4d03658255c1cf719a2592d5eb')

build() {
  cd "listSerialPortsC-${pkgver}"
  # Upstream compiles a bundled libserialport copy in; link the system library instead.
  ${CC:-gcc} ${CPPFLAGS} ${CFLAGS} ${LDFLAGS} -o listserialportsc main.c -lserialport
}

package() {
  cd "listSerialPortsC-${pkgver}"
  install -Dm755 listserialportsc "${pkgdir}/usr/bin/listserialportsc"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
