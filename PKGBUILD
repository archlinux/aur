# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=futon-bin
pkgver=1.4.0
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
sha256sums_x86_64=('14b7afb9189fc876ff7362d7eb252d0291011e4ad506c6af091f3e7e6bac5d88')
sha256sums_aarch64=('89c56afadd22bede1b9740d0a9ee1c98cab2b3cb168da24ad34010fda3ec0f66')

package() {
  install -Dm755 "futon" "${pkgdir}/usr/bin/futon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
