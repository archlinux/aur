# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=monospace-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Draw ASCII and Unicode diagrams in the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/andresmoschini/monospace"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/monospace-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/monospace-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b873b5781986427acc453044e1673f3d16a34a090c12e0ae93da709f1d60f0eb')
sha256sums_aarch64=('d1d24329626f0bf6ecd5a3939ed1b86486d9b106f8c74150c442e1d725d34ae2')

package() {
  cd "monospace-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 "monospace" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
