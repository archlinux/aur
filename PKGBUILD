# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=playconsole-cli-bin
pkgver=0.5.20
pkgrel=1
pkgdesc="Scriptable command-line client for Google Play Console"
arch=('x86_64' 'aarch64')
url="https://github.com/AndroidPoet/playconsole-cli"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/playconsole-cli_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/playconsole-cli_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('d8fd16afb4b449d38eb240ed0fb992c66616148d8ca86f3ad7d7ea0a45ebef63')
sha256sums_aarch64=('df1e0f9c3c2ce9537476a66145203682782903aae3a87d838d7e583fe8941081')

package() {
  install -Dm755 "playconsole-cli" "${pkgdir}/usr/bin/playconsole-cli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
