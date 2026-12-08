# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pyrra-bin
pkgver=0.10.2
pkgrel=1
pkgdesc="Manage Prometheus-based service level objectives (SLOs)"
arch=('x86_64' 'aarch64')
url="https://github.com/prometheus-community/pyrra"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pyrra_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pyrra_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('e86b8cc1c44057cf2f72915b8c0e9c1e6d5c3573d23f9abce51b0921d3252d2f')
sha256sums_aarch64=('a05955e111b1306b8789d94f7b685445d5680f51991216bac5c2dc9f24af1fb1')

package() {
  install -Dm755 "pyrra" "${pkgdir}/usr/bin/pyrra"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
