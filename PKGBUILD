# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=threatdeck-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Threat intelligence monitoring and alerting for the terminal"
arch=('x86_64')
url="https://github.com/gripebomb/threatdeck"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/gripebomb/threatdeck/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ThreatDeck-x86_64-linux")
sha256sums=('e6440dcc77b029faa3e403ffa10960f903c1e6ad4619e362b0b0c4ecd6276c8d')
sha256sums_x86_64=('d782368186f0abe0c6d99b97e72918202372b4d807ef8769abc3a5f52f5090bf')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ThreatDeck"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
