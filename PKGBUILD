# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=floe-bin
pkgver=1.12.11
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
sha256sums_x86_64=('0432a2dabf29f58cc5cdee6481a57a78c03c7e6bd0014ca9d0247b25c4a0b90c')
sha256sums_aarch64=('017d590389c466cfb08f08136c583739fe277c8d55da46f8d3aa89c28b036624')

package() {
  install -Dm755 "floe" "${pkgdir}/usr/bin/floe"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
