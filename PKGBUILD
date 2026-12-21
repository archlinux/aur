# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=loki-vl-proxy-bin
pkgver=2.492.3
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
sha256sums_x86_64=('42850d1a02b9b576b58124d33534a76deb34a7b98cf3a39c4f829ad699c8bd84')
sha256sums_aarch64=('ce116b5534e9ada49b52a9673d69f35110ad80c1d1d3da2976b05a4a900fae31')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/loki-vl-proxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
