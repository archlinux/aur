# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=futon-bin
pkgver=1.4.3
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
sha256sums_x86_64=('799faf95ab0ccd57fc5217bab713f48236d5b9a9028ca9c51e5a5b57fde0afcd')
sha256sums_aarch64=('ea4abbcabb71b8a49c6aa894f38e8ac33f8416f6ff54ab781fb2d70c770268a0')

package() {
  install -Dm755 "futon" "${pkgdir}/usr/bin/futon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
