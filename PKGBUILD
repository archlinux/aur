# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=absotui-bin
pkgver=0.16.1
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
sha256sums_x86_64=('dbc4c189f8e727aa721f0bc972ce33466e0daff4e36abeabb3d1675c60411186')
sha256sums_aarch64=('7814680ed70ad0c413be3c270de1d3ea4accdfc09c628718ffc700c39c793ffa')

package() {
  install -Dm755 "absotui" "${pkgdir}/usr/bin/absotui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
