# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=looker-cli-bin
pkgver=1.4.0
pkgrel=1
pkgdesc="Command-line tool for Looker content management"
arch=('x86_64' 'aarch64')
url="https://github.com/looker-open-source/looker-cli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/looker-cli_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/looker-cli_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ad5dbf3348eebee6e4a06b2e14a9d22c94f7dbc091e41617d0ded7983b1a77e7')
sha256sums_aarch64=('910fcf27417a230f8fde8aa5d1ad9274f48f707da32ba4627ca38621bc3c98aa')

package() {
  install -Dm755 "looker-cli" "${pkgdir}/usr/bin/looker-cli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
