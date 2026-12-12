# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=redis-rover-bin
pkgver=0.1.1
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
sha256sums_x86_64=('b4cd2c955ee370d1b36d3877f493290519d99130715d4779b6a4e34c141f7fe5')
sha256sums_aarch64=('11300f0be49a5d6931e917220481b59636d4d3ca304e6dbeab01d12d701dc397')

package() {
  install -Dm755 rrover -t "${pkgdir}/usr/bin"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
