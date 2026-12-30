# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=forge-tui-bin
pkgver=0.8.1
pkgrel=1
pkgdesc="Terminal workspace with a file manager, Git client, code search and embedded shell"
arch=('x86_64' 'aarch64')
url="https://github.com/creature-studio/forge"
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('git: view and manage Git repositories')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/creature-studio/forge/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/forge-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/forge-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('bc43fd555713424bee7df82de5698d081b41e485dcf2fede48478260812d9999')
sha256sums_x86_64=('ae126ada7cc28d1fa00f738469814a8e7b01d5cfbaf640b48e216a4ad8312326')
sha256sums_aarch64=('9184b0b4d3b0a6dd175fb738d866f0d50a16cf0c099632777b5520e9c96eda01')

package() {
  install -Dm755 "forge" "${pkgdir}/usr/bin/forge-tui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
