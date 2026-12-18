# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mc-router-bin
pkgver=1.58.0
pkgrel=1
pkgdesc="Route Minecraft client connections to backend servers by requested address"
arch=('x86_64' 'aarch64')
url="https://github.com/itzg/mc-router"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mc-router_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mc-router_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('eeb8c48866d5e8f0df211534f6b6ef4d2169a7f998a159d0e7ab1860a4dc7f97')
sha256sums_aarch64=('54e79f7cae8b46a7b18ff1680bc903e9c2b2b84c15363f1612d694bc1e390f8d')

package() {
  install -Dm755 "mc-router" "${pkgdir}/usr/bin/mc-router"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
