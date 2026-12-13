# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=turnable-bin
pkgver=0.10.4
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
sha256sums_x86_64=('d6fe893889eeff348ab2449020cfdeb4b73d279430161abcf8f54005c7a1cb34')
sha256sums_aarch64=('de055788767cbf5539bf0c7b243119ea1e37dacdc94c94a646cdce36b2f9a472')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/turnable"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
