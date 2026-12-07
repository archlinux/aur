# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=astartectl-bin
pkgver=26.5.0
pkgrel=1
pkgdesc="Command-line client for the Astarte IoT platform"
arch=('x86_64' 'aarch64')
url="https://github.com/astarte-platform/astartectl"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/astarte-platform/astartectl/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/astartectl_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/astartectl_${pkgver}_linux_arm64.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('a4c6739a8f88060f5d17fc96bfc369b813c082594741df51f4dd0c4facb78c0d')
sha256sums_aarch64=('0d7353254d1420e5eb316b064ab1e7bca40f815fbd8f327835dfcf6c4a9ab0bc')

package() {
  install -Dm755 "astartectl" "${pkgdir}/usr/bin/astartectl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
