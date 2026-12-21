# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clickclack-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="Chat app for humans and AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/clickclack"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/clickclack_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/clickclack_${pkgver}_linux_aarch64.tar.gz")
sha256sums_x86_64=('6aa8e1c218db81b4bbf4ecfd4d0f47d96e89570d3cb843db46b772121bc972df')
sha256sums_aarch64=('98847b36918ba279364fbf5c822ca97a72430acebb16d585aedb813b3d1074f4')

package() {
  install -Dm755 "clickclack" "${pkgdir}/usr/bin/clickclack"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
