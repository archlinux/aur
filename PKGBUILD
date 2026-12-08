# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goeland-bin
pkgver=0.30.1
pkgrel=1
pkgdesc="Turn RSS and Atom feeds into email digests"
arch=('x86_64' 'aarch64')
url="https://github.com/slurdge/goeland"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/slurdge/goeland/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/goeland_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/goeland_linux_arm64")
sha256sums=('5f58f9f89cccb9dbc3e358596b8215847994244110068e10553243f4f49e6780')
sha256sums_x86_64=('9e68786dadb65a3cd74e8a25d4d3b55eebde62db35ffb88ff1345bce049e4dde')
sha256sums_aarch64=('d9b004905e2590bc5a889bc15c651194ac4f9638c293a31820c974f39b47bca6')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/goeland"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
