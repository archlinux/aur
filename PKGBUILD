# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=absotui-bin
pkgver=0.16.2
pkgrel=1
pkgdesc="A fast, keyboard-driven TUI client for Audiobookshelf (self-hosted audiobook/podcast server)"
arch=('x86_64' 'aarch64')
url="https://github.com/pdwaldrop/absotui"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/pdwaldrop/absotui/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/absotui-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/absotui-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('f445fedac048cf7e6b615d104775bac7704df48793e53764313d6457c050a83c')
sha256sums_aarch64=('afb0183eeb25153815e5601af9aa8a32a296ab892ff813852a2187a736694678')

package() {
  install -Dm755 "absotui" "${pkgdir}/usr/bin/absotui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
