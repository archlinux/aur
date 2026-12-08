# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gh-infra-bin
pkgver=0.23.0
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
sha256sums_x86_64=('ae6010af9ea635abc52c418f2480e0ce53b28c9e55f300cfedbe8e40c1028678')
sha256sums_aarch64=('4dabf0f2d3fd45cd8c35613674669cad09c3dd05eb3fc926eaa35a321b9c53af')

package() {
  install -Dm755 "gh-infra" "${pkgdir}/usr/bin/gh-infra"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
