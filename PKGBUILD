# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=transmission-telegram-bin
pkgver=2.4.0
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
sha256sums_x86_64=('169bedde312b27422c5059e7f13bb2cddc9d8dcb405b3e813d8e5fd8728c8bee')
sha256sums_aarch64=('c023636577f2e6ebd788f3262358c36b3ce183fc40f2241051c101114bf85a46')

package() {
  install -Dm755 "./transmission-telegram" "${pkgdir}/usr/bin/transmission-telegram"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
