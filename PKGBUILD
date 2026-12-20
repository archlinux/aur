# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aprsdigi
pkgver=3.11.0
pkgrel=1
pkgdesc="APRS digipeater and monitor for AX.25 packet radio interfaces"
arch=('x86_64' 'aarch64')
url="https://github.com/n2ygk/aprsdigi"
license=('GPL-2.0-only')
depends=('glibc' 'libax25')
makedepends=('groff')
optdepends=('ax25-tools: send the beacon from aprsbeacon.service')
backup=('etc/logrotate.d/aprsdigi')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d4e038c3c5df059abd98efe9b9269d6096d854958fa77e110cf78154a5379640')

prepare() {
  cd "${pkgname}-${pkgver}"
  sed -i 's|/usr/sbin/|/usr/bin/|; /^StandardOutput=syslog/d' aprsdigi.service aprsbeacon.service
  sed -i '/^StopWhenUnneeded=/d; s/^\[Unit\]$/&\nStopWhenUnneeded=true/' aprsbeacon.service
  autoreconf -fi
}

build() {
  cd "${pkgname}-${pkgver}"
  ./configure --prefix=/usr --sbindir=/usr/bin --mandir=/usr/share/man
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  # These describe helper programs that are not installed.
  rm "${pkgdir:?}/usr/share/man/man8/"{fiforead,fifowrite}.8
  install -Dm644 aprsdigi.service aprsbeacon.service -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 aprsdigi.logrotate "${pkgdir}/etc/logrotate.d/aprsdigi"
  install -Dm644 README.md examples/README.examples examples/aprsdigi.conf examples/axports -t "${pkgdir}/usr/share/doc/${pkgname}"
}
