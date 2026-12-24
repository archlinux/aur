# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rtl-ais
pkgver=0.4
pkgrel=1
pkgdesc="AIS ship position receiver and decoder for RTL-SDR dongles"
arch=('x86_64' 'aarch64')
url="https://github.com/dgiardini/rtl-ais"
license=('GPL-2.0-or-later')
depends=('glibc' 'rtl-sdr')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a3d126ae8641ebf00ebddab7c888f935789ad45a7be6468f9b96f7b6a722907d')

build() {
  cd "${pkgname}-${pkgver}"
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 rtl_ais -t "${pkgdir}/usr/bin"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
