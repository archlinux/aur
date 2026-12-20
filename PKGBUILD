# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pam_script
pkgver=1.1.9
pkgrel=1
pkgdesc="PAM module that runs scripts at authentication, password change and session events"
arch=('x86_64' 'aarch64')
url="https://github.com/jeroennijhof/pam_script"
license=('GPL-2.0-or-later')
depends=('coreutils' 'glibc' 'pam' 'sh')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('0aab103d318e3048ccc6f8285950f99284c814f996d2dcbcae8f10d3b8bd8cfe')

prepare() {
  cd "${pkgname}-${pkgver}"
  autoreconf -fi
}

build() {
  cd "${pkgname}-${pkgver}"
  ./configure --prefix=/usr --sysconfdir=/etc/pam-script --libdir=/usr/lib/security
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  install -Dm644 README -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 etc/README.examples etc/logscript etc/tally -t "${pkgdir}/usr/share/doc/${pkgname}/examples"
}
