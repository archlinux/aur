# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=turnable-bin
pkgver=0.10.3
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
sha256sums=('41aa4ab43a77000f2121a7bfd2bc51675a95eaa21107343020140b7a6fcf2af6')
sha256sums_x86_64=('d2fac124878973df9a7216f9e6f492505464520efd7e888471908ca0924cac45')
sha256sums_aarch64=('8e6ced9911105aa8ab3e4579edf166ea1ddfdd62d5c59a686469535356a164b5')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/turnable"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
