# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=keen-code-bin
pkgver=0.77.0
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
sha256sums_x86_64=('bfa1cd2a3e49c2a6c2d5740e2acd884566c288b3d0866db1e9a137005a849e51')
sha256sums_aarch64=('6c141ed3c3c7a847971dcfadbed7e0ee459c31cb7a19aedcee64e5c19a284345')

package() {
  install -Dm755 "keen" "${pkgdir}/usr/bin/keen"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
