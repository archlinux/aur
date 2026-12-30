# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gh-infra-bin
pkgver=0.27.1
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
sha256sums_x86_64=('901b10b0f7a1bd50a034a479d99663e7094a674e42139543c296ad8c553968c1')
sha256sums_aarch64=('715210bf4e576cefc9f276e1905a171de99e6e8f3f66763fc47a4ab39fcec696')

package() {
  install -Dm755 "gh-infra" "${pkgdir}/usr/bin/gh-infra"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
