# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tele-tui-bin
pkgver=2.1.9
pkgrel=1
pkgdesc="Keyboard-first Telegram client for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/sorokin-vladimir/tele"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'tele-bin')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tele_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tele_linux_arm64.tar.gz")
sha256sums_x86_64=('25733cb85523a899a9dec8308184267d0443f23b30ab36d4c08fbf064dafc1ad')
sha256sums_aarch64=('3f2fdbed16b535b9cea0403205b0ec3add2a6e7b2ff1ebcb957852cf8156e0ed')

package() {
  install -Dm755 "tele" "${pkgdir}/usr/bin/tele"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
