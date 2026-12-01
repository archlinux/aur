# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=transmission-telegram-bin
pkgver=2.3.0
pkgrel=1
pkgdesc="Control Transmission through a Telegram bot"
arch=('x86_64' 'aarch64')
url="https://github.com/pyed/transmission-telegram"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/transmission-telegram_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/transmission-telegram_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('7018aba6d97ef163222c707f173ceb47953becb8c7f9ae1f06634a8ef6b03ace')
sha256sums_aarch64=('032395c68b046b5b244540ce643fee570e1676402b11d4b06ac12c89c20b1928')

package() {
  install -Dm755 "./transmission-telegram" "${pkgdir}/usr/bin/transmission-telegram"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
