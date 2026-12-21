# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openapi-changes-bin
pkgver=0.6.0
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
sha256sums_x86_64=('d9c34545489fba89f0d18aa65b83595ed60785309ee281e31a5e18f59ba4a5c6')
sha256sums_aarch64=('617c4ee70b47794f5a99c4d97b529489996f93ad72e1f1858d5acc651bb7b93b')

package() {
  install -Dm755 "openapi-changes" "${pkgdir}/usr/bin/openapi-changes"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
