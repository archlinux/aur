# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=perses-bin
pkgver=0.55.2
pkgrel=1
pkgdesc="The CNCF sandbox for observability visualisation"
arch=('x86_64' 'aarch64')
url="https://github.com/perses/perses"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/perses_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/perses_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('89152c66a9167bc14d5001e4d2e406f3d3a93274c53f3636c619c605f5ba6155')
sha256sums_aarch64=('877d427724f28e34c1c33ff0867f28a7c881f75d9d2054ce05af79224aef794e')

package() {
  install -Dm755 "percli" "${pkgdir}/usr/bin/percli"
  install -Dm755 "perses" "${pkgdir}/usr/bin/perses"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
