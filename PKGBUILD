# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sympozium-bin
pkgver=0.13.1
pkgrel=1
pkgdesc="Coordination layer for multi-agent AI"
arch=('x86_64' 'aarch64')
url="https://github.com/sympozium-ai/sympozium"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/sympozium-ai/sympozium/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sympozium-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sympozium-linux-arm64.tar.gz")
sha256sums=('b52696dc0457bf58616f5017e5146b2932611b9357bb9824c7c91183fc36471f')
sha256sums_x86_64=('afb9b6f13364cc631a826e5fa126f2c155f142d7a6f4ffe4768b8bfee00d3419')
sha256sums_aarch64=('8b379c327a230f950f38e4d0f0300b557a6fed4ed25c9f9bab11f52c9ce341eb')

package() {
  install -Dm755 "sympozium" "${pkgdir}/usr/bin/sympozium"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
