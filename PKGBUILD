# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=terminal-space-program-bin
pkgver=0.76.0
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
sha256sums_x86_64=('e069e2a2ffefbae2a91b2826fae1123f958f8ec9b4f7286537db50662bdc4a03')
sha256sums_aarch64=('6f93b0f17a655845a27bbb2492bacc3b4791060edbba425fb40e9796710d805a')

package() {
  install -Dm755 "terminal-space-program" "${pkgdir}/usr/bin/terminal-space-program"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
