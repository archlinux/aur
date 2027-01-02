# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=knary-bin
_pkgname=knary
pkgver=3.5.7
pkgrel=1
pkgdesc="HTTP(S) and DNS canary bot with Slack, Discord, Teams, Telegram and Pushover alerts"
arch=('x86_64' 'aarch64')
url="https://github.com/sudosammy/knary"
license=('GPL-3.0-only')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE.md::https://raw.githubusercontent.com/sudosammy/knary/v${pkgver}/LICENSE.md")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/knary-${pkgver}-linux-amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/knary-${pkgver}-linux-arm64")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('2de55b24b3851aed39057183390c1c7db240f19705d23c858f9f46727bf65a45')
sha256sums_aarch64=('fb5a76ecdb19b5b18593441fba2dfb4006e1b218aaca39eb957cef053dfe6672')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/knary"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
