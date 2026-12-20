# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pnscan
pkgver=1.14.1
pkgrel=1
pkgdesc="Multi-threaded TCP port scanner that can send and match strings"
arch=('x86_64' 'aarch64')
url="https://github.com/ptrrkssn/pnscan"
license=('BSD-3-Clause')
depends=('glibc')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d7c569900cd7cdcaafdc0de74de12cc44988f7ad76917b5a2c224aa9de5fc3f8')

build() {
  cd "${pkgname}-${pkgver}"
  ./configure --prefix=/usr
  make pnscan
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 pnscan -t "${pkgdir}/usr/bin"
  install -Dm644 pnscan.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 README -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
