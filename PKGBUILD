# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zwasm-bin
pkgver=2.13.0
pkgrel=1
pkgdesc="Fast, spec-compliant WebAssembly runtime"
arch=('x86_64' 'aarch64')
url="https://github.com/zwasm/zwasm"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zwasm/zwasm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zwasm-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zwasm-linux-aarch64.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('ad87c6929dd5c7ce197f5d564349693f6fb4b7fdb83147cf7a159a5e6c8ea2c3')
sha256sums_aarch64=('40d98faa4fa93136592d9ac2e37cf3a7f14e0455f2cdb01e713438bf018520e6')

package() {
  install -Dm755 "zwasm" "${pkgdir}/usr/bin/zwasm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
