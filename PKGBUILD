# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=grpc-health-probe-bin
pkgver=0.4.65
pkgrel=1
pkgdesc="Command-line tool to health-check gRPC applications"
arch=('x86_64' 'aarch64')
url="https://github.com/grpc-ecosystem/grpc-health-probe"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/grpc-ecosystem/grpc-health-probe/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/grpc_health_probe-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/grpc_health_probe-linux-arm64")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('8ead5bb481af9ae94f809dca53b1f3eed3e5ffd43d7193eb80cc9a01bc9f21cc')
sha256sums_aarch64=('565ac711945e3e027cb4edcb4e9c7f02a47187fe2c95933b8848983a0ff96a29')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/grpc_health_probe"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
