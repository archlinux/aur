# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openapi-changes-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="OpenAPI breaking changes detector"
arch=('x86_64' 'aarch64')
url="https://github.com/pb33f/openapi-changes"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/openapi-changes_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/openapi-changes_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9f31cdd47ca3b23823090b9fc666310b3956f1eb7ff69a0e28ba3d7ebbd0b434')
sha256sums_aarch64=('2dc0c6aef06f4c701c8c6af5aeff92cdfeb682c48862b3f54188ce04b3caffdc')

package() {
  install -Dm755 "openapi-changes" "${pkgdir}/usr/bin/openapi-changes"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
