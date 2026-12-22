# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=crosslink-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="LLM API gateway with load balancing, failover, rate limiting, budgets and caching"
arch=('x86_64' 'aarch64')
url="https://github.com/HotRiceNoodles/CrossLink"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/crosslink_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/crosslink_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('57ff98fe02985d0f5e0b567a3c4ddb5cbb79beb99c4b1535fb598a2a0acb0ec8')
sha256sums_aarch64=('ce8bafb00f24fca68b64db83c38e61730335e2e3512fa2a45b0726492eca69c6')

package() {
  install -Dm755 "crosslink" "${pkgdir}/usr/bin/crosslink"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
