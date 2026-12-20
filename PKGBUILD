# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gh-infra-bin
pkgver=0.25.0
pkgrel=1
pkgdesc="Declarative GitHub infrastructure management via YAML"
arch=('x86_64' 'aarch64')
url="https://github.com/babarot/gh-infra"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gh-infra_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gh-infra_linux_arm64.tar.gz")
sha256sums_x86_64=('6d54d503228815cfab75659183c4f6bed42ac7e8f626733e48d9fc7967d66817')
sha256sums_aarch64=('6b0661e4ed03df1bfe7066283ef9b6af69455ad09eef01faf19a93990f1b7b3d')

package() {
  install -Dm755 "gh-infra" "${pkgdir}/usr/bin/gh-infra"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
