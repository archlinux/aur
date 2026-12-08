# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pathviz-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Small packet path visualizer for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/iximiuz/pathviz"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pathviz_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pathviz_linux_arm64.tar.gz")
sha256sums_x86_64=('0705b185e3d9df309694cb4b5d701894f9fcec2b3e7faf1e44d94781dd2373de')
sha256sums_aarch64=('351772db46757c9c9ed9907d1befe21571ed7c97a29034a927cea0976ef1dddf')

package() {
  install -Dm755 "pathviz" "${pkgdir}/usr/bin/pathviz"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
