# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rememory-bin
pkgver=0.0.25
pkgrel=1
pkgdesc="Digital safe with multiple keys held by people you trust"
arch=('x86_64' 'aarch64')
url="https://github.com/eljojo/rememory"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/eljojo/rememory/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/rememory-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/rememory-linux-arm64")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('a95211755b55b27b4c5015c729ebabb3d8a1048a564300ff824b405a7eaac716')
sha256sums_aarch64=('983800563461a0bf1406d5afe0046274df140bb2ccffa55099523713806e544b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rememory"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
