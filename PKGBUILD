# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=devtui-bin
pkgver=0.37.0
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
sha256sums_x86_64=('72de286819fcfcd472d74f11e1350d5feca3365939ad599df1d1d16b3449c630')
sha256sums_aarch64=('cdbb73530eb27af43121b8ad0c1cae3fb36a1f9ccdc09ddf930d721ae1613087')

package() {
  install -Dm755 "devtui" "${pkgdir}/usr/bin/devtui"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
