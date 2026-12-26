# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=iptv-proxy-bin
pkgver=4.10.2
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
sha256sums_x86_64=('01a4e29e4d53c03f75f04cf1ce2e38cebe022a6e1b0acd758447d17641be5a63')
sha256sums_aarch64=('b67fcc9667bb4899e304c714f587c533d4232f21e106135ae187baf1387ad8ab')

package() {
  install -Dm755 "iptv-proxy" "${pkgdir}/usr/bin/iptv-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
