# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fullsend-bin
pkgver=0.60.0
pkgrel=1
pkgdesc="Autonomous agentic engineering CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/fullsend-ai/fullsend"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fullsend_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/fullsend_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('47aa8c1fa6be153478b229a8d7d8b9750363af9c361fee28c2f8a37c2bb997ee')
sha256sums_aarch64=('9c49d76c9db7add946cbbdb40ef071a73b5e29bb76382ab8c99cfe005b5dfea0')

package() {
  install -Dm755 "fullsend" "${pkgdir}/usr/bin/fullsend"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
