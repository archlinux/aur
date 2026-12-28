# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=floe-bin
pkgver=1.12.13
pkgrel=1
pkgdesc="Encrypted peer-to-peer file transfer with no accounts or uploads"
arch=('x86_64' 'aarch64')
url="https://github.com/jannskiee/floe"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/floe_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/floe_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('804f586532ad82bf3910ee3813431bb8df614ae6a55e249b606522b04e3dfcea')
sha256sums_aarch64=('e84098980c50aed7d7c7b6393f99e9227cdfefb0eab05250c8613dc294c15087')

package() {
  install -Dm755 "floe" "${pkgdir}/usr/bin/floe"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
