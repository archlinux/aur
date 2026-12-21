# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=frontier-bin
pkgver=0.125.0
pkgrel=1
pkgdesc="User management platform for identity, access and billing"
arch=('x86_64' 'aarch64')
url="https://github.com/raystack/frontier"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/frontier_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/frontier_Linux_arm64.tar.gz")
sha256sums_x86_64=('4b2ac7c4774f1f9d2c4e5f0528b79c3d55bd7ab63cc226a7a0cf581483e98df0')
sha256sums_aarch64=('9a61108e5c5cf7c0b9f4a4cd2b660065c37f0795e21142b3773fb0ee61c0d8d5')

package() {
  install -Dm755 "frontier" "${pkgdir}/usr/bin/frontier"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
