# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=transok-bin
pkgver=0.5.7
pkgrel=1
pkgdesc="LAN file sharing tool"
arch=('x86_64' 'aarch64')
url="https://github.com/bent2685/transok"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/bent2685/transok/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/transok-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/transok-${pkgver}-linux-arm64.tar.gz")
sha256sums=('c949e6a57a197bf801525c2d61482e991311868c564b936a7e444f88e6510c34')
sha256sums_x86_64=('d606dbc6ffd337f5cbf6de1dc1d345fe66d2b4047c29c6259b712794c015fd3e')
sha256sums_aarch64=('57c5646c72f28bcf8354edad6e147551ca9770969c4c36f53ec64259060c8e7e')

package() {
  install -Dm755 "transok" "${pkgdir}/usr/bin/transok"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
