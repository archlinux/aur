# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zanadir-bin
pkgver=0.33.0
pkgrel=1
pkgdesc="CI/CD security tool that finds missing pipeline security checks"
arch=('x86_64' 'aarch64')
url="https://github.com/MustacheCase/zanadir"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zanadir_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zanadir_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('2ea215845d4f4baf3f0a272dd114e34d5cfb58355f3a51448731988f6e4eadc4')
sha256sums_aarch64=('04e5c52b79314200c079058798dd580f64a67e95623208b391e5012221e30b5d')

package() {
  install -Dm755 "zanadir" "${pkgdir}/usr/bin/zanadir"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
