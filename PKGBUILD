# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ordewell-bin
pkgver=0.18.5
pkgrel=1
pkgdesc="Turn one goal into a plan graph run by parallel coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/ordewell/ordewell"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ordewell/ordewell/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ordewell-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ordewell-linux-arm64.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('6653068029c17378bfba3d8cef9c655a287767c94436e5e89d14ff3cef37066b')
sha256sums_aarch64=('1ec75f1ec349cd12aaad3b4110673a6ef4d256e17dd2ee9cb70474ff082caaef')

package() {
  install -Dm755 "ordewell" "${pkgdir}/usr/bin/ordewell"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
