# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=statlite-bin
pkgver=0.11.2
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
sha256sums_x86_64=('e83522fb296eb1b538694063d789c3fb2eb1ba8e0afa9883b7aad628f659351a')
sha256sums_aarch64=('a0b15885b8c5a34164435aa01548e717718642c95a9db631b5052553d5a86094')

package() {
  install -Dm755 "statlite" "${pkgdir}/usr/bin/statlite"
  install -Dm644 "LICENSE-Chart.js.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-Orbitron.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
