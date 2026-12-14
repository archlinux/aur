# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=turnable-bin
pkgver=0.10.10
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
sha256sums_x86_64=('030968bbdd6ba4a1f7a4ff869f108e34511539d1f0c06a2043e6e056e68cff32')
sha256sums_aarch64=('61d208f187c41c54b56195f9e8960d254c4bf2b4d9c6989fb2004e4ea66e4612')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/turnable"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
