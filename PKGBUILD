# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=grpc-health-probe-bin
pkgver=0.4.64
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
sha256sums_x86_64=('c31c3681887865fc797338e2c8292c8b4316f608999b0a374d453b3bbc6efdd1')
sha256sums_aarch64=('40af53764b6991b7865373a56590ffe9794d3b888a345434f7085b7dde14095a')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/grpc_health_probe"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
