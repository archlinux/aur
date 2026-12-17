# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=noodle-rest-bin
pkgver=1.1.1
pkgrel=1
pkgdesc="REST client where the repository is the workspace"
arch=('x86_64' 'aarch64')
url="https://github.com/noodle-rest/noodle"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'noodle-bin')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/noodle-rest/noodle/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/noodle-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/noodle-linux-arm64")
sha256sums=('fcf353912854f70ba3768b3755a934d16b8cbc98ed183cc1e8124639b179ef01')
sha256sums_x86_64=('74d58590496bbba5bd09117e6552ad6b23afc77c57ac0758d692a741cfcfbb5c')
sha256sums_aarch64=('bc4cbb5d9bece1d4746fbc5fb9823762184d8105ab4b52b9415b688cb491d636')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/noodle"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
