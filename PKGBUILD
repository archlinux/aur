# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miabi-bin
pkgver=1.10.38
pkgrel=1
pkgdesc="Self-hosted platform-as-a-service with GitOps, registry and monitoring"
arch=('x86_64' 'aarch64')
url="https://github.com/miabi-io/miabi"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/miabi_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/miabi_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3771df6f1c2f19f4df7966c48e2bea0be0b44207fe59168ddd787f6715e378d9')
sha256sums_aarch64=('50ee5acb90797ba3fdbf44c1c529ad166b6b73b14545a9985b4b32154df22969')

package() {
  install -Dm755 "miabi" "${pkgdir}/usr/bin/miabi"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
