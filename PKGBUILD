# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mobius-bin
pkgver=0.24.1
pkgrel=1
pkgdesc="Hotline server"
arch=('x86_64' 'aarch64')
url="https://github.com/jhalter/mobius"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mobius_server_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mobius_server_Linux_arm64.tar.gz")
sha256sums_x86_64=('4748fd9f7231ab8c11920aa0f492b2f205354abc6fa8ee796de2de0f34aa512f')
sha256sums_aarch64=('83f562cf14a1e2bd6e0126ec7a763845c25509b0c0a2aed7d7f515395952c563')

package() {
  install -Dm755 "mobius-hotline-server" "${pkgdir}/usr/bin/mobius-hotline-server"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
