# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=token-monitor-tui-bin
pkgver=0.2.19
pkgrel=1
pkgdesc="Terminal dashboard and rate-limit scheduler for AI coding subscriptions and token ledgers"
arch=('x86_64')
url="https://github.com/xzy9565/token-monitor"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/token-monitor-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d9d4fc155d81e66772ed95ad3417b878a5fd3470f1f24444d7183418c1fc4961')

package() {
  install -Dm755 "token-monitor" "${pkgdir}/usr/bin/token-monitor"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
