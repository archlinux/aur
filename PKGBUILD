# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=terminal-space-program-bin
pkgver=0.77.1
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
sha256sums_x86_64=('54fb230f6b3cb4a6de31017e27cc6e7f5387b20406162ad897ff6a54a9b2107a')
sha256sums_aarch64=('606b132c5b4302ec6b427e179e8c3c3808f49187617c99f410a5ebbf30b7f297')

package() {
  install -Dm755 "terminal-space-program" "${pkgdir}/usr/bin/terminal-space-program"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
