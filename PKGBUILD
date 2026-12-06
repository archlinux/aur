# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=turnable-bin
pkgver=0.9.0
pkgrel=1
pkgdesc="VPN core for tunneling through TURN or SFU servers"
arch=('x86_64' 'aarch64')
url="https://github.com/TheAirBlow/Turnable"
license=('GPL-2.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/TheAirBlow/Turnable/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/turnable-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/turnable-linux-arm64")
sha256sums=('8177f97513213526df2cf6184d8ff986c675afb514d4e68a404010521b880643')
sha256sums_x86_64=('2d0fa7c7c4203575201b95994bb74b54257b14ab46c54982269aa1be2a2f715e')
sha256sums_aarch64=('4d96cbaec44a0f8325f17d370a21e626200a0a174c2298f0dbd2c5bacc46c727')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/turnable"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
