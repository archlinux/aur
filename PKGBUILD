# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=redis-rover-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Terminal UI for browsing and editing Redis databases"
arch=('x86_64' 'aarch64')
url="https://github.com/danik-tro/redis-rover"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/danik-tro/redis-rover/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rrover-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rrover-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('47964123fc932cc9e8a33291ffcbda489b162f5be6475c4bc2b0abc784dc08c7')
sha256sums_x86_64=('fc01eb57905a057cb4e16d851373ff137bff97dc353d35c7d3f63cad9d908846')
sha256sums_aarch64=('cb5f2bc01017fba38743d4712f7ef04a399ace82c1b7343153c8055659f9671e')

package() {
  install -Dm755 rrover -t "${pkgdir}/usr/bin"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
