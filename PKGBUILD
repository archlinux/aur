# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=loki-vl-proxy-bin
pkgver=2.456.0
pkgrel=1
pkgdesc="Loki-compatible API proxy for VictoriaLogs"
arch=('x86_64' 'aarch64')
url="https://github.com/reliablyobserve/loki-vl-proxy"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/reliablyobserve/loki-vl-proxy/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/loki-vl-proxy-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/loki-vl-proxy-linux-arm64")
sha256sums=('3d5c69d1a5e5ac0a98438bf911525865b6b750e83d5af2e45503e392dad8cdc5')
sha256sums_x86_64=('63fcedc48dc4823e07080f5340fa181a1e76ed07ce98f91571d4685c9af294e2')
sha256sums_aarch64=('b8ec67ea0532758f10602b2a376fa9df94182bae24100c067400f9e442cd7da7')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/loki-vl-proxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
