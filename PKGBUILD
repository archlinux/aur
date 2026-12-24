# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=abacus-tui-bin
pkgver=0.13.0
pkgrel=1
pkgdesc="Interactive terminal UI for visualizing and navigating Beads issue tracking projects"
arch=('x86_64' 'aarch64')
url="https://github.com/ChrisEdwards/abacus"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'abacus-git')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/abacus_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/abacus_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('91493caf02b6e5e2f142044aed1c83fbe162b0617a010fe0b127c50c9446c322')
sha256sums_aarch64=('95a4ddc89aad49f5a1161b35c471de0ba2d65b08cf603108e2434922d77f3a03')

package() {
  install -Dm755 "abacus" "${pkgdir}/usr/bin/abacus"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
