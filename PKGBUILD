# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zeroid-bin
pkgver=1.51.1
pkgrel=1
pkgdesc="Identity management for autonomous AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/highflame-ai/zeroid"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zeroid_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zeroid_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('74c9425e0c28af14a0158ad3fba34746aa2a31c30e482008fd01a8c41ee969a7')
sha256sums_aarch64=('2423c102397437d6d49e4f1985792690936a2807e6ee4a05538933f585bc2b2e')

package() {
  install -Dm755 "zeroid" "${pkgdir}/usr/bin/zeroid"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
