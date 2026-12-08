# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wpprobe-bin
_pkgname=wpprobe
pkgver=0.12.13
pkgrel=1
pkgdesc="Fast WordPress plugin enumeration tool"
arch=('x86_64' 'aarch64')
url="https://github.com/chocapikk/wpprobe"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE.md::https://raw.githubusercontent.com/chocapikk/wpprobe/v${pkgver}/LICENSE.md")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/wpprobe_v${pkgver}_linux_amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/wpprobe_v${pkgver}_linux_arm64")
sha256sums=('5af74d0c4bbc953f4d4515edb8b0754114d517e28581097ffca7e7e6ab2ec27d')
sha256sums_x86_64=('10f16f11f006156f1cfdc90c487711c7e374a6e95faef563f3c124b85058cb1a')
sha256sums_aarch64=('4545d18f72ee2b1ac0ab16cc49b4eb49f085e3b6df51351aae38b9d2affd1a65')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/wpprobe"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
