# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=statlite-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Lightweight self-hosted application monitoring for small servers"
arch=('x86_64' 'aarch64')
url="https://github.com/PVRLabs/statlite"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/statlite_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/statlite_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e16189eb40c979f7dacf40c98be43200ac1246dbf7b1a4e8751d5f79c123893a')
sha256sums_aarch64=('d86c3bb9b1f54adaa5b308b619833dcc537bedd72822b2600f7b17e4cfde2110')

package() {
  install -Dm755 "statlite" "${pkgdir}/usr/bin/statlite"
  install -Dm644 "LICENSE-Chart.js.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-Orbitron.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
