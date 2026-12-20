# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tele-tui-bin
pkgver=2.1.10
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
sha256sums_x86_64=('d35633db447bf062df82e600e3a36fdecdb51544eeafd99d0b178a46d575160a')
sha256sums_aarch64=('64f618f776348afc5cbaf32e843952fe430cc63146f3424cf8cf7b834215c3ed')

package() {
  install -Dm755 "tele" "${pkgdir}/usr/bin/tele"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
