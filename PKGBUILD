# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fullsend-bin
pkgver=0.59.0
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
sha256sums_x86_64=('73e4b62ee74a0a7578d3b81cc81166f5db0985e94b2afb8f9d65c24081fc9b79')
sha256sums_aarch64=('950a9324e4466de288ec8cbaf08f4ab884dac768122aa1eaaab4c6291d20a9c0')

package() {
  install -Dm755 "fullsend" "${pkgdir}/usr/bin/fullsend"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
