# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=futon-bin
pkgver=1.4.4
pkgrel=1
pkgdesc="TUI manga reader"
arch=('x86_64' 'aarch64')
url="https://github.com/KabosuNeko/Futon"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/futon_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/futon_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3e87e4fe30204ff21a2051274c60333ad8594a020989c384c663544e86ef2594')
sha256sums_aarch64=('8bcd6edad657f792c15768c31fc0ab52717bf617d6401d007e7d602b67300b75')

package() {
  install -Dm755 "futon" "${pkgdir}/usr/bin/futon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
