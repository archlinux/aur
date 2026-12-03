# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tele-tui-bin
pkgver=2.1.6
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
sha256sums_x86_64=('559fcc78cc22cab495b9afefe9124ad013a12aba19f394adea9e2606b73c3559')
sha256sums_aarch64=('cc3fafc828b196948d7c8c2432a9af069de9767152e8f2a867429d59800e22ff')

package() {
  install -Dm755 "tele" "${pkgdir}/usr/bin/tele"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
