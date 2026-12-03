# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agentsecrets-bin
pkgver=3.4.0
pkgrel=1
pkgdesc="Zero-knowledge credential infrastructure for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/The-17/agentsecrets"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agentsecrets_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agentsecrets_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f0b7dc657677f7b1b9a3c77830c41b3206f4783ad96dc0e38e153d3ec96c5114')
sha256sums_aarch64=('cb7b360e9b113a60b4ad2d5650b3f08283d99ec19e7e20e0148470f42cec12bb')

package() {
  install -Dm755 "agentsecrets" "${pkgdir}/usr/bin/agentsecrets"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
