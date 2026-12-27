# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ogcode-bin
pkgver=0.68.0
pkgrel=1
pkgdesc="Local-first AI teammate and agent environment"
arch=('x86_64' 'aarch64')
url="https://github.com/prasenjeet-symon/ogcode"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ogcode_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ogcode_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('16533dfc1a90093e4daa3cb4df49ae83e0b26cd0141369c065379f1c7da0f801')
sha256sums_aarch64=('0be99a85ac795bf12d0e3006bcaa39ba4f107b08c1c6e4e468164f2784f8ce7c')

package() {
  install -Dm755 "ogcode" "${pkgdir}/usr/bin/ogcode"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
