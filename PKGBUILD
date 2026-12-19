# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=toughradius-bin
pkgver=9.4.1
pkgrel=1
pkgdesc="RADIUS server for ISPs, enterprise networks and carriers"
arch=('x86_64' 'aarch64')
url="https://github.com/talkincode/toughradius"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/talkincode/toughradius/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/toughradius_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/toughradius_linux_arm64")
sha256sums=('7538072c5f3a33968503503ef849e6d79590d17e3b75a438b988e616e0b53041')
sha256sums_x86_64=('d0ce96b90c8bb358c2bc197e5a7e2df4ae100ca2cdcfcee9992da3da3c7fe229')
sha256sums_aarch64=('53ee661f5a0e0404996e23c6310e82990bcd00b04be733ac9df58da4eef0e2e9')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/toughradius"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
