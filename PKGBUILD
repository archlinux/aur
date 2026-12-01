# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=threatdeck-bin
pkgver=0.6.0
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
sha256sums_x86_64=('7734e067a6ba7e6d977ff853a1958a694ee93d5a112cf8f01fb3a825bc0b3287')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ThreatDeck"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
