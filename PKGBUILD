# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=monospace-bin
pkgver=0.1.11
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
sha256sums_x86_64=('1f1fa4473ab93f80057c6c3e7f84fab42e0be7aa770d9d4e9bdf377f4df2d6dc')
sha256sums_aarch64=('fbeeafcf5713b41452f5cf8365cf4a1330f30be6c7b7cc902ef7bed198147131')

package() {
  cd "monospace-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 "monospace" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
