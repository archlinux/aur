# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=terminal-space-program-bin
pkgver=0.72.0
pkgrel=1
pkgdesc="Terminal orbital-mechanics rocket simulator"
arch=('x86_64' 'aarch64')
url="https://github.com/jasonfen/terminal-space-program"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/terminal-space-program-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/terminal-space-program-linux-arm64.tar.gz")
sha256sums_x86_64=('dec779bea31421f3c488b0c94a6985cd8870019cb33ff6509ac826c4b044cfd6')
sha256sums_aarch64=('f2c3672e38445dfed9e7cf4c88a68476dc4a01a86441dff7ee4ab0edbb36bf74')

package() {
  install -Dm755 "terminal-space-program" "${pkgdir}/usr/bin/terminal-space-program"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
