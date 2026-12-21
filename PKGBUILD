# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gifgrep-bin
pkgver=0.4.7
pkgrel=1
pkgdesc="Search for GIFs from the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/steipete/gifgrep"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gifgrep_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gifgrep_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('07d4a8cbeac125ba340a6d5e131e7f9b60629d7983507dea80ef39445c781f29')
sha256sums_aarch64=('241510b29f65e16b0270ec6419fd730682fb1e2102965b6abf72345b7e513be4')

package() {
  install -Dm755 "./gifgrep" "${pkgdir}/usr/bin/gifgrep"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
