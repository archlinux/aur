# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=playconsole-cli-bin
pkgver=0.5.18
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
sha256sums_x86_64=('bf5d431d6d789850501bbfa20262223d2bb4eaac28985d840933d153b2a6d682')
sha256sums_aarch64=('4e929c95c163fd364ab4d59f2b5750f321c59342f7a4962e3f1d44109b146fda')

package() {
  install -Dm755 "playconsole-cli" "${pkgdir}/usr/bin/playconsole-cli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
