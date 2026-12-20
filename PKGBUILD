# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clawgod-bin
pkgver=2.4.1
pkgrel=1
pkgdesc="ClawGod is a runtime patch applied to the official Claude Code"
arch=('x86_64' 'aarch64')
url="https://github.com/0Chencc/clawgod"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/0Chencc/clawgod/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/clawgod-import-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/clawgod-import-linux-arm64")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('8fb9af824df5be41527397187f952ac0ec043d4a6cae05732dd29b976a84aada')
sha256sums_aarch64=('08abc00d953621ff68d9860a505559ec772c7226ad41d25cee7abac4f80db579')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/clawgod-import"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
