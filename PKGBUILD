# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=floe-bin
pkgver=1.12.12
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
sha256sums_x86_64=('23c88f3cc92a371ebada5fac6f583e720f252d03703104e127d3bbeb82b40b3c')
sha256sums_aarch64=('2dec6d4106f6e3b59e72b9dc7ffb5c4ea305d5950205945bfe3a4c3200962855')

package() {
  install -Dm755 "floe" "${pkgdir}/usr/bin/floe"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
