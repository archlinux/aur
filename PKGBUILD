# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tsflow-bin
pkgver=1.8.0
pkgrel=1
pkgdesc="Network flow visualizer for Tailscale"
arch=('x86_64' 'aarch64')
url="https://github.com/rajsinghtech/tsflow"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tsflow-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tsflow-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('4c1c050ca0ca6f7725d1691a1bed6a90b4afe8dab8d82c9c90aa7d9fd6b1b92e')
sha256sums_aarch64=('5881bbd66ee2db81b98b14c843e780ac7c1d3654b8e5b50a661b212b60bddc48')

package() {
  install -Dm755 "tsflow" "${pkgdir}/usr/bin/tsflow"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
