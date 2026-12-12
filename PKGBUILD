# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aspect-cli-bin
pkgver=2026.50.66
pkgrel=1
pkgdesc="Correct, fast and usable Bazel wrapper CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/aspect-build/aspect-cli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/aspect-${pkgver}.x86_64_linux.bottle.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/aspect-${pkgver}.arm64_linux.bottle.tar.gz")
sha256sums_x86_64=('a1896da0aa1ee29175e74cef916c8d02c1085fd0ded58bfe652db0f0e1ebe638')
sha256sums_aarch64=('64af5eedd54a2f24d5ad6055531a4c1ac693df77c1e68ff43d8eaf516f0b0b9f')

package() {
  install -Dm755 "aspect/${pkgver}/bin/aspect" "${pkgdir}/usr/bin/aspect"
  install -Dm644 "aspect/${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "aspect/${pkgver}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
