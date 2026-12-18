# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=supercov-bin
pkgver=5.2.5
pkgrel=1
pkgdesc="Code coverage for AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/supercorp-ai/supercov"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/supercov-cli-linux-x64-gnu-${pkgver}.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/supercov-cli-linux-arm64-gnu-${pkgver}.tgz")
sha256sums_x86_64=('66b290fb932b33457a99ec51ee6ea2305138e8cbdd09e87469b55c22b4dfec48')
sha256sums_aarch64=('81b5c3f1602627d4b891aa28da6d552e57c97e728a628d958b0bfe17b2152127')

package() {
  install -Dm755 "package/bin/supercov" "${pkgdir}/usr/bin/supercov"
  install -Dm644 "package/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "package/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
