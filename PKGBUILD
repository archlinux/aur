# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=iptv-proxy-bin
pkgver=4.7.3
pkgrel=1
pkgdesc="IPTV reverse proxy for M3U/M3U8 playlists and Xtream Codes accounts"
arch=('x86_64' 'aarch64')
url="https://github.com/pierre-emmanuelj/iptv-proxy"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/iptv-proxy_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/iptv-proxy_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('294ce3025fcad77703687daad569f6e4f09ddc06654a063eccb2328d36a18ac0')
sha256sums_aarch64=('f5d1635c4c18989c4c9d0c046a76488f93ab2520baaa63197ed262a6fa83f6da')

package() {
  install -Dm755 "iptv-proxy" "${pkgdir}/usr/bin/iptv-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
