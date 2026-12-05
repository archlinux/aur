# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=keen-code-bin
pkgver=0.75.0
pkgrel=1
pkgdesc="Context-aware terminal coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/mochow13/keen-code"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/keen_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/keen_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a5b1d57a13da87433c79aa514781ef86e3eb65e9bde92e9481f285e7ffb3d49f')
sha256sums_aarch64=('6cf8bbe1c6801f7367b0f34dc8b33672ac120dc087184b6d2dd2ed6fcf12366f')

package() {
  install -Dm755 "keen" "${pkgdir}/usr/bin/keen"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
