# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=keen-code-bin
pkgver=0.78.0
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
sha256sums_x86_64=('6457bf6ce437e10aef38ce79952af694374d4f27c24dcc8bfece0e77956a74ed')
sha256sums_aarch64=('ad903d30505a4c47bf124087bcf9787cf6c91c16f266d595cf17718c52807c7c')

package() {
  install -Dm755 "keen" "${pkgdir}/usr/bin/keen"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
