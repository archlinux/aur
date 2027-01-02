# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=devtui-bin
pkgver=0.38.0
pkgrel=1
pkgdesc="Collection of developer tools in one TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/skatkov/devtui"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/devtui_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/devtui_Linux_arm64.tar.gz")
sha256sums_x86_64=('5b9b5f75c4ad87ca8df690d48419ff8876173564d2c335a5096bff2ae8197abc')
sha256sums_aarch64=('4ae6fda7bc566a4e39c83004bb3994419d51608f4f560aab6bc555dbac7836fe')

package() {
  install -Dm755 "devtui" "${pkgdir}/usr/bin/devtui"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
