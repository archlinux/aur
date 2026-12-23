# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zeroid-bin
pkgver=1.50.2
pkgrel=1
pkgdesc="Identity management for autonomous AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/highflame-ai/zeroid"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zeroid_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zeroid_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('00522cabf12851f9def5e0dd8ad472d3864ad6514bc5bca96a2dc31a26e285b1')
sha256sums_aarch64=('e40fe61c2200960f2ef727b7b9197187b386228e61a3e877e6743a2b8d9b2422')

package() {
  install -Dm755 "zeroid" "${pkgdir}/usr/bin/zeroid"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
